"""Check an organization's data, such as a proposed O2A configuration, against the formal model of O2A.

usage:  python check.py <file.yaml or file.json>
        python check.py <file> --unchecked 3,4,5     also list the statements of sections 3, 4 and 5 that this tool
                                                     cannot check, so that you check them by reading
        python check.py --unchecked                  list them for every section, without checking a file
needs:  pip install jsonschema pyyaml

Five kinds of finding, each with the statements it rests on:
  BREAKS     the data break a statement.
  LOCKED     a Configuration Artifact is present while an artifact it depends on is not Validated or Iterated (3.14).
             O2A says such an artifact is not unlocked; it does not say that writing it is an error. Explain it.
  REFERENCE  a value names an object that is not in the file. Add the object, or say that it lives elsewhere.
  CHECK      something the statements suggest without saying it outright. Read them and decide.
  ID         two objects share one identifier, so one hides the other. Give each its own.

A reference to an object that is in the file must point to an object of the right class: an owner that must be an
internal Node and names an external Node BREAKS the statements of that field.

The formal model is non-normative. The statements are O2A: where this tool and a statement disagree, the statement wins.
"""
import io, json, os, re, sys

try:
    import jsonschema
    import yaml
except ImportError:
    sys.exit("check.py needs two Python libraries: pip install jsonschema pyyaml")

try:
    sys.stdout.reconfigure(encoding="utf-8")
except AttributeError:
    pass

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP = json.load(io.open(os.path.join(HERE, "model", "o2a-map.json"), encoding="utf-8"))
SCHEMA = json.load(io.open(os.path.join(HERE, "model", "o2a.schema.json"), encoding="utf-8"))
RELEASE = json.load(io.open(os.path.join(HERE, "references", "statements.json"), encoding="utf-8"))
TEXT = {s["n"]: s["text"] for s in RELEASE["statements"]}
CLASSES = MAP["classes"]
GOOD = ("VALIDATED", "ITERATED")
NAMES = {"CA_UNITYP": "CA-UNITYP", "CA_UNILIF": "CA-UNILIF", "CA_CUSNED": "CA-CUSNED", "CA_OFFTAX": "CA-OFFTAX",
         "CA_PLMGMT": "CA-PLMGMT", "CA_SHRSVC": "CA-SHRSVC", "CA_GTMACC": "CA-GTMACC"}
# 3.15 to 3.20: what each artifact depends on; "UNILIF*" is the effective CA-UNILIF basis, explicit or implicit
DEPENDS = {"CA_CUSNED": [], "CA_UNITYP": [], "CA_OFFTAX": ["CA_CUSNED", "CA_UNITYP"], "CA_UNILIF": ["CA_UNITYP"],
           "CA_PLMGMT": ["UNILIF*"], "CA_SHRSVC": ["CA_PLMGMT"], "CA_GTMACC": ["CA_CUSNED", "CA_UNITYP", "UNILIF*"]}
DEP_STATEMENT = {"CA_OFFTAX": "3.16", "CA_UNILIF": "3.17", "CA_PLMGMT": "3.18", "CA_SHRSVC": "3.19", "CA_GTMACC": "3.20"}
BASIS = ["CA_CUSNED", "CA_UNITYP", "CA_OFFTAX", "CA_PLMGMT"]   # 3.34
# 10.10 to 10.12: the parameter that each payment model of a shared service uses
PARAMETER = {"PERCENTAGE_OF_REVENUE": "revenue_percent", "FIXED_PER_EMPLOYEE": "amount_per_employee",
             "FIXED_ALLOCATION": "fixed_amount"}

findings = []


def add(kind, statements, where, field, message):
    findings.append((kind, statements, where, field, message))


# ---------------------------------------------------------------- the schema (the statements the model translates)

def walk(path):
    cls, prop = MAP["root"], None
    strings = [i for i, s in enumerate(path) if isinstance(s, str)]
    for k, i in enumerate(strings):
        prop = path[i]
        slot = CLASSES.get(cls, {}).get("slots", {}).get(prop)
        if slot is None:
            break
        if slot["range"] in CLASSES and k + 1 < len(strings):
            cls = slot["range"]
    return cls, prop


def explain(err, data):
    path = list(err.absolute_path)
    record = data
    for step in path[:2]:
        try:
            record = record[step]
        except (KeyError, IndexError, TypeError):
            break
    rid = record.get("id", "?") if isinstance(record, dict) else "?"
    slot = None
    if err.validator == "required":
        slot = re.match(r"'([^']+)'", err.message).group(1)
        cls, _ = walk(path + ["__object__"])
    elif path and isinstance(path[-1], int):
        c2, s2 = walk(path[:-1])
        rng = CLASSES.get(c2, {}).get("slots", {}).get(s2, {}).get("range") if s2 else None
        if s2 and rng not in CLASSES:
            cls, slot = c2, s2
        else:
            cls, _ = walk(path + ["__object__"])
    else:
        cls, slot = walk(path)
    info = CLASSES.get(cls, {"rules": [], "slots": {}, "statements": []})
    refs = []
    sp = [str(p) for p in err.absolute_schema_path]   # the full path, also for an error inside an anyOf
    if "then" in sp:
        i = sp.index("then")
        # the rule belongs to the object where the generated allOf sits, which can be above the object in error
        names = [sp[k + 1] for k in range(i - 1) if sp[k] == "properties"]
        rule_cls = walk(names + ["__object__"])[0] if names else cls
        rules, rule = CLASSES.get(rule_cls, {}).get("rules", []), None
        if i >= 2 and sp[i - 2] == "allOf" and sp[i - 1].isdigit() and int(sp[i - 1]) < len(rules):
            rule = rules[int(sp[i - 1])]          # the generated allOf keeps the order of the rules
        elif len(rules) == 1:
            rule = rules[0]
        else:
            rule = next((r for r in rules if slot in r["post_slots"]), None)
        if rule:
            refs = rule["statements"]
    if not refs and slot:
        refs = info["slots"].get(slot, {}).get("statements", [])
    if not refs:
        refs = info["statements"]
    return rid, refs, slot or "-", err.message


def check_schema(data):
    validator = jsonschema.validators.validator_for(SCHEMA)(SCHEMA)
    for err in validator.iter_errors(data):
        for e in (list(err.context) if err.validator == "anyOf" and err.context else [err]):
            rid, refs, slot, msg = explain(e, data)
            add("BREAKS", refs, rid, slot, msg if len(msg) < 160 else msg[:157] + "...")


# ---------------------------------------------------------------- references between objects

def collect_ids(node, out):
    if isinstance(node, dict):
        if isinstance(node.get("id"), str):
            if node["id"] in out:
                add("ID", [], node["id"], "id", "another object in the file has the same identifier")
            out.add(node["id"])
        for v in node.values():
            collect_ids(v, out)
    elif isinstance(node, list):
        for v in node:
            collect_ids(v, out)


def article(name):
    return ("an " if name[:1] in "AEIOU" else "a ") + name


def index_types(node, cls, out):
    """The class of every object of the file that has an identifier, from the list or the field it sits in."""
    if isinstance(node, list):
        for v in node:
            index_types(v, cls, out)
        return
    if not isinstance(node, dict):
        return
    if isinstance(node.get("id"), str) and cls in CLASSES:
        out.setdefault(node["id"], cls)
    for key, value in node.items():
        slot = CLASSES.get(cls, {}).get("slots", {}).get(key)
        if slot and slot["range"] in CLASSES:
            for v in (value if isinstance(value, list) else [value]):
                if isinstance(v, dict):
                    index_types(v, slot["range"], out)


def check_references(node, cls, ids, types, where):
    if isinstance(node, list):
        for v in node:
            check_references(v, cls, ids, types, where)
        return
    if not isinstance(node, dict):
        return
    where = node.get("id", where)
    for key, value in node.items():
        slot = CLASSES.get(cls, {}).get("slots", {}).get(key)
        if not slot:
            continue
        rng = slot["range"]
        if rng in CLASSES:
            if CLASSES[rng]["identified"]:
                for v in (value if isinstance(value, list) else [value]):
                    if isinstance(v, str) and v not in ids:
                        add("REFERENCE", slot["statements"], where, key, "%s is not in the file" % v)
                    elif isinstance(v, str) and types.get(v) and types[v] not in CLASSES[rng].get("subclasses", [rng]):
                        add("BREAKS", slot["statements"] or CLASSES[cls]["statements"], where, key,
                            "%s is %s, and this field takes %s" % (v, article(types[v]), article(rng)))
                    elif isinstance(v, dict):
                        check_references(v, rng, ids, types, where)
            else:
                check_references(value, rng, ids, types, where)


# ---------------------------------------------------------------- what ties several objects together

def as_dict(x):
    return x if isinstance(x, dict) else {}


def dicts(x):
    return [v for v in x if isinstance(v, dict)] if isinstance(x, list) else []


def strings(x):
    return [v for v in x if isinstance(v, str)] if isinstance(x, list) else []


def check_configuration(data):
    # a value of the wrong shape is already a BREAKS of the schema: here it is skipped, so that the checks go on
    data = {k: dicts(v) for k, v in data.items()}
    by_id = {}
    for key, items in data.items():
        for x in items:
            if isinstance(x.get("id"), str):
                by_id[x["id"]] = x
    unit_types = {u["id"]: u for u in data.get("unit_types", []) if isinstance(u.get("id"), str)}
    stages = {s["id"]: s for s in data.get("node_lifecycle_stages", []) if isinstance(s.get("id"), str)}
    roots = data.get("roots", [])
    defaults = {}
    gtm = None        # the stages CA-GTMACC lists, when a CA-GTMACC is in force
    gtm_weak = None   # a CA-GTMACC that is not Validated or Iterated: its identifier and its state

    for org in data.get("organizations", []):
        oid = org.get("id", "?")
        arts = {}
        for a in dicts(as_dict(org.get("configuration")).get("artifacts")):
            if a.get("kind") in arts:
                add("CHECK", ["3.1"], a.get("id", oid), "kind",
                    "a second %s in the same configuration; this tool reads only the first"
                    % NAMES.get(a.get("kind"), a.get("kind")))
                continue
            arts[a.get("kind")] = a
        state = {k: a.get("state") for k, a in arts.items()}
        defaults.update(as_dict(as_dict(arts.get("CA_SHRSVC")).get("shared_service_defaults")))
        if "CA_GTMACC" in arts:
            # a Draft artifact does not govern yet (3.11, 3.12): its stages are applied only once it is in force
            if state.get("CA_GTMACC") in GOOD:
                gtm = set(strings(arts["CA_GTMACC"].get("external_offering_stages")))
            else:
                gtm_weak = (arts["CA_GTMACC"].get("id", oid), state.get("CA_GTMACC") or "without a state")
        unilif_explicit = "CA_UNILIF" in arts
        # 3.23 to 3.26: the effective CA-UNILIF basis
        if unilif_explicit:
            unilif_ok, unilif_why = state["CA_UNILIF"] in GOOD, "CA-UNILIF is %s (3.26)" % state["CA_UNILIF"]
        else:
            unilif_ok = state.get("CA_UNITYP") in GOOD
            unilif_why = ("CA-UNILIF is omitted, so one implicit stage counts as Validated (3.24, 3.25)" if unilif_ok
                          else "CA-UNILIF is omitted, and the implicit stage needs a Validated CA-UNITYP (3.24)")
        for kind, a in arts.items():
            missing, draft = [], False
            for dep in DEPENDS.get(kind, []):
                if dep == "UNILIF*":
                    if not unilif_ok:
                        missing.append(unilif_why)
                        draft = draft or state.get("CA_UNILIF") == "DRAFT" or state.get("CA_UNITYP") == "DRAFT"
                elif state.get(dep) not in GOOD:
                    missing.append("%s is %s" % (NAMES[dep], state.get(dep) or "absent"))
                    draft = draft or state.get(dep) == "DRAFT"
            if missing:
                marked = " It is marked %s, yet it is not unlocked." % a.get("state") if a.get("state") in GOOD else ""
                add("LOCKED", ["3.14", DEP_STATEMENT.get(kind, "3.15")] + (["3.11"] if draft else []),
                    a.get("id", oid), "state",
                    "%s is present while %s.%s" % (NAMES.get(kind, kind), "; ".join(missing), marked))
        # 3.35
        if org.get("operational"):
            weak = ["%s is %s" % (NAMES[k], state.get(k) or "absent") for k in BASIS if state.get(k) not in GOOD]
            if weak:
                add("BREAKS", ["3.35", "3.34"], oid, "operational",
                    "the organization is marked operational, but %s" % "; ".join(weak))
        # 3.37: shared-service Offerings need a CA-SHRSVC that is in force; a Draft one unlocks nothing (3.11)
        if data.get("shared_service_offerings"):
            if "CA_SHRSVC" not in arts:
                add("BREAKS", ["3.37"], oid, "configuration", "there are shared-service Offerings and no CA-SHRSVC")
            elif state.get("CA_SHRSVC") not in GOOD:
                add("LOCKED", ["3.37", "3.11"], arts["CA_SHRSVC"].get("id", oid), "state",
                    "there are shared-service Offerings, and CA-SHRSVC is %s, so it does not unlock them"
                    % state.get("CA_SHRSVC"))
        # 3.22: with an explicit CA-UNILIF, one lifecycle definition per Unit Type
        if unilif_explicit:
            with_stages = {s.get("unit_type") for s in stages.values()}
            for uid in unit_types:
                if uid not in with_stages:
                    if state["CA_UNILIF"] == "DRAFT":
                        add("CHECK", ["3.22", "3.10"], uid, "node_lifecycle_stages",
                            "CA-UNILIF is still in Draft and has no lifecycle definition for this Unit Type yet")
                    else:
                        add("BREAKS", ["3.22"], uid, "node_lifecycle_stages",
                            "CA-UNILIF is written explicitly and has no lifecycle definition for this Unit Type")

    # the tree of Nodes: 4.10, 5.8, 5.9, 5.10, 7.5
    root_id = roots[0].get("id") if roots else None
    nodes = {n["id"]: n for n in data.get("internal_nodes", []) if isinstance(n.get("id"), str)}
    for nid, n in nodes.items():
        parent = n.get("parent") or root_id
        ut = unit_types.get(n.get("unit_type"), {})
        perm = as_dict(ut.get("hierarchy_permission"))
        if parent and perm and perm.get("may_have_parent") is False:
            add("BREAKS", ["5.9"] + ([] if n.get("parent") else ["5.10"]), nid, "parent",
                "its Unit Type permits no parent, and %s is its Parent%s"
                % (parent, "" if n.get("parent") else " by default"))
        ptype = (nodes.get(parent) or next((r for r in roots if r.get("id") == parent), {})).get("unit_type")
        pperm = as_dict(unit_types.get(ptype, {}).get("hierarchy_permission"))
        if parent and pperm and pperm.get("may_contain_children") is False:
            add("BREAKS", ["5.8"] + ([] if n.get("parent") else ["5.10"]), nid, "parent",
                "the Unit Type of its Parent %s permits no children" % parent)
        seen, p = {nid}, n.get("parent")
        while p in nodes:
            if p in seen:
                add("BREAKS", ["4.10"], nid, "parent", "the chain of Parents comes back to this Node")
                break
            seen.add(p)
            p = nodes[p].get("parent")
    for n in list(nodes.values()) + roots:
        st = stages.get(n.get("lifecycle_stage"))
        if st and n.get("unit_type") and st.get("unit_type") != n.get("unit_type"):
            add("BREAKS", ["7.5"], n.get("id", "?"), "lifecycle_stage",
                "%s is a stage of %s, and the Node's Unit Type is %s" % (st["id"], st.get("unit_type"), n["unit_type"]))

    # Offerings: 5.24, 8.13, 10.4, 10.16 (an internal owner, 8.5, 8.8, 10.5, and a Bundle's owner, 11.29, are in the model)
    root_type = roots[0].get("unit_type") if roots else None
    types = {t["id"]: t for tax in data.get("offering_taxonomies", []) for t in dicts(tax.get("types"))
             if isinstance(t.get("id"), str)}
    for o in data.get("ordinary_offerings", []) + data.get("shared_service_offerings", []):
        owner = by_id.get(o.get("owner"), {})
        ut = unit_types.get(owner.get("unit_type"), {})
        if ut.get("node_archetype") == "CONTAINER":
            add("BREAKS", ["5.24"], o.get("id", "?"), "owner",
                "its owner %s has a Unit Type with the Container archetype" % o.get("owner"))
    for o in data.get("ordinary_offerings", []):
        owner = by_id.get(o.get("owner"), {})
        t = types.get(o.get("taxonomy_type"))
        if t and owner.get("unit_type") and owner.get("unit_type") != root_type \
                and owner["unit_type"] not in strings(t.get("selling_unit_types")):
            add("BREAKS", ["8.13"], o.get("id", "?"), "taxonomy_type",
                "%s does not list %s, the Unit Type of the owner" % (t["id"], owner["unit_type"]))
    for o in data.get("shared_service_offerings", []):
        owner = by_id.get(o.get("owner"), {})
        ut = unit_types.get(owner.get("unit_type"))
        if ut is not None and not ut.get("may_provide_shared_services"):
            add("BREAKS", ["10.4"], o.get("id", "?"), "owner",
                "the Unit Type of %s does not permit shared-service provision" % o.get("owner"))
        param = PARAMETER.get(o.get("payment_model"))
        if param and o.get(param) is None and defaults.get(param) is None and data.get("organizations"):
            add("BREAKS", ["10.16", "10.15"], o.get("id", "?"), param,
                "it omits %s, and CA-SHRSVC gives no default for it" % param)

    # Composition: 11.8, the components of a Bundle and its open Composes Into Relations (a Relation with an end date
    # records a component that has left the Bundle)
    composes = {}
    for r in data.get("relations", []):
        if r.get("relation_type") == "COMPOSES_INTO" and not r.get("end_date"):
            composes.setdefault(r.get("target_offering"), set()).add(r.get("source"))
    for b in data.get("bundles", []):
        listed, related = set(strings(b.get("components"))), composes.get(b.get("id"))
        if related is not None and related != listed:
            add("CHECK", ["11.8"], b.get("id", "?"), "components",
                "its components and its open Composes Into Relations differ: only in components %s, only in Relations %s"
                % (sorted(listed - related) or "-", sorted(related - listed) or "-"))

    # Go-to-market access, 3.8. An Offering is offered to external Nodes when it carries the mark for external sale
    # (8.9) or an external Node buys it through a Purchase. A Bundle is sold by Root (11.30); the formal model reads
    # CA-GTMACC as applying to the owner of each of its components. What holds for a Unit Type none of whose stages
    # is listed, O2A does not say: the tool asks. Both are CHECK, because the Purchase may come from an earlier stage.
    # A CA-GTMACC that is still in Draft does not govern yet (3.11, 3.12): the tool says so and applies none of it.
    offerings = {o["id"]: o for k in ("ordinary_offerings", "bundles") for o in data.get(k, [])
                 if isinstance(o.get("id"), str)}
    bundle_ids = {b.get("id") for b in data.get("bundles", [])}
    external_ids = {x["id"] for k in ("external_nodes", "external_buyers") for x in data.get(k, [])
                    if isinstance(x.get("id"), str)}
    bought_outside = {p.get("offering") for p in data.get("purchases", []) if p.get("buyer") in external_ids}
    offered_outside = [oid for oid, o in offerings.items() if o.get("external_sale_mark") or oid in bought_outside]
    if gtm is None and gtm_weak and offered_outside:
        add("CHECK", ["3.8", "3.11", "3.12"], gtm_weak[0], "state",
            "CA-GTMACC is %s, so it does not govern yet which Unit Types may offer to external Nodes, and %s offered "
            "to them: %s" % (gtm_weak[1], "this Offering is" if len(offered_outside) == 1 else "these Offerings are",
                             ", ".join(offered_outside)))
    if gtm is not None:
        listed_types = {stages[s].get("unit_type") for s in gtm if s in stages}

        def gate(oid, owner_id, how):
            owner = by_id.get(owner_id) or {}
            ut, st = owner.get("unit_type"), owner.get("lifecycle_stage")
            if not ut:
                return
            if ut not in listed_types:
                add("CHECK", ["3.8"], oid, "owner",
                    "%s; CA-GTMACC lists no stage of %s, the Unit Type of its owner %s, and O2A does not say whether "
                    "such a Unit Type may offer to external Nodes: ask the organization" % (how, ut, owner_id))
            elif st and st not in gtm:
                add("CHECK", ["3.8"], oid, "owner",
                    "%s; CA-GTMACC does not list %s, the stage of its owner %s" % (how, st, owner_id))

        def components(bid, seen):
            """The components of a Bundle that are not Bundles, also inside the Bundles it contains (11.27)."""
            for c in strings((offerings.get(bid) or {}).get("components")):
                if c in seen:
                    continue
                seen.add(c)
                if c in bundle_ids:
                    yield from components(c, seen)
                else:
                    yield c

        for oid in offered_outside:
            o = offerings[oid]
            if oid in bundle_ids:
                for c in components(oid, {oid}):
                    gate(c, (offerings.get(c) or {}).get("owner"),
                         "it is a component of %s, which is offered to external Nodes (the formal model's reading)" % oid)
            else:
                gate(oid, o.get("owner"), "it is offered to external Nodes")

    # 6.5: an external Node that buys through a Purchase names its Customer type
    for p in data.get("purchases", []):
        buyer = by_id.get(p.get("buyer")) or {}
        if p.get("buyer") in external_ids and not buyer.get("customer_type"):
            add("BREAKS", ["6.5"], p.get("id", "?"), "buyer",
                "%s is an external Node with no Customer type, and it buys through this Purchase" % p.get("buyer"))

    # Purchases: 13.9 and 13.12. A Purchase that names no equation uses the one of its Offering (8.12); the model
    # checks the Milestones only when the Purchase names its equation, so the tool looks at the Offering.
    sold = dict(offerings)
    bought_from_outside = {o["id"]: o for o in data.get("external_offerings", []) if isinstance(o.get("id"), str)}
    sold.update(bought_from_outside)
    for p in data.get("purchases", []):
        pid, off = p.get("id", "?"), sold.get(p.get("offering")) or {}
        milestones = dicts(p.get("milestones"))
        bi = as_dict(off.get("billable_interface"))
        versions = dicts(bi.get("versions"))
        # the equations the Offering has had: today's, those of its Billable Interface versions and those of its
        # recorded changes. A Purchase names no version, so it may be older than a change (9.14, 9.57): then the
        # person reads, and the finding is a CHECK.
        known = {off.get("equation")} | {v.get("equation") for v in versions}
        for change in dicts(off.get("equation_changes")):
            known |= {change.get("previous_equation"), change.get("new_equation")}
        known = {e for e in known if isinstance(e, str)}
        kind = "CHECK" if len(known) > 1 else "BREAKS"
        named = p.get("equation")
        equation = named
        if named and known and named not in known:
            add("CHECK", ["13.1", "10.32" if p.get("offering") in bought_from_outside else "8.12"], pid, "equation",
                "it names %s, and its Offering %s uses %s, with no version and no recorded change that used %s: "
                "a Purchase buys one Offering, which has one business equation"
                % (named, p.get("offering"), off.get("equation") or " or ".join(sorted(known)), named))
        if not named:
            equation = off.get("equation")
            if equation == "FIXED_PRICE_PER_SCOPE":
                for m in milestones:
                    if not m.get("scope"):
                        add(kind, ["13.9", "13.10"], m.get("id", pid), "scope",
                            "it names no scope; its Purchase names no equation and its Offering %s uses Fixed price "
                            "per scope, so each Milestone names one scope of the Interface terms" % p.get("offering"))
            if milestones and equation and equation != "FIXED_PRICE_PER_SCOPE":
                add(kind, ["13.12"], pid, "milestones",
                    "it has Milestones and names no equation, and its Offering %s uses %s" % (p.get("offering"), equation))
            elif milestones and not equation:
                add("CHECK", ["13.12", "13.9"], pid, "milestones",
                    "it has Milestones and names no equation, and the equation of its Offering is not in the file: "
                    "only a Purchase that uses Fixed price per scope has Milestones")
            elif equation == "FIXED_PRICE_PER_SCOPE" and not milestones and p.get("state") in ("ACTIVE", "TERMINATED"):
                add(kind, ["13.9"], pid, "milestones",
                    "it names no equation, its Offering %s uses Fixed price per scope, and it is %s with no Milestone"
                    % (p.get("offering"), p.get("state")))
        if equation != "FIXED_PRICE_PER_SCOPE" or not milestones:
            continue
        effective = [v for v in versions if v.get("id") == bi.get("effective_version")] or versions
        ever = {s.get("scope") for v in versions for s in dicts(as_dict(v.get("terms")).get("scopes"))}
        now = {s.get("scope") for v in effective for s in dicts(as_dict(v.get("terms")).get("scopes"))}
        if not ever:
            continue
        for m in milestones:
            if not isinstance(m.get("scope"), str):
                continue
            if m["scope"] not in ever:
                add("BREAKS", ["13.9"], m.get("id", pid), "scope",
                    "%r is not one of the scopes of the Interface terms of %s" % (m["scope"], p.get("offering")))
            elif m["scope"] not in now:  # a scope of an earlier version: the Purchase may be older than the change
                add("CHECK", ["13.9"], m.get("id", pid), "scope",
                    "%r is a scope of an earlier version of the Interface terms of %s, not of the effective one: "
                    "check which version this Purchase was activated on" % (m["scope"], p.get("offering")))

    # Joint Ventures: 15.13, every constructor is one of the parties
    for jv in data.get("joint_ventures", []) + [r for r in data.get("revenue_splits", [])
                                                if r.get("variant") == "JOINT_VENTURE"]:
        outside = [c for c in strings(jv.get("constructors")) if c not in strings(jv.get("parties"))]
        if outside:
            add("BREAKS", ["15.13"], jv.get("id", "?"), "constructors",
                "%s %s not among its parties" % (", ".join(outside), "is" if len(outside) == 1 else "are"))

    # P&L objectives: 19.30
    pairs = {}
    for ob in data.get("p_and_l_objectives", []):
        key = (ob.get("unit_type"), ob.get("stage"))
        if key in pairs:
            add("BREAKS", ["19.30"], "%s at %s" % key, "p_and_l_objectives",
                "two P&L objectives for the same Unit Type and Node Lifecycle Stage")
        pairs[key] = ob
        st = stages.get(ob.get("stage"))
        if st and ob.get("unit_type") and st.get("unit_type") != ob.get("unit_type"):
            add("CHECK", ["19.29", "3.21"], "%s at %s" % key, "stage",
                "the stage belongs to %s; stages are configured per Unit Type" % st.get("unit_type"))


CONFIG_CHECKS = ["3.11", "3.14", "3.15", "3.16", "3.17", "3.18", "3.19", "3.20", "3.22", "3.24", "3.25", "3.26",
                 "3.35", "3.37", "4.10", "5.8", "5.9", "5.10", "5.24", "7.5", "8.13", "10.4", "10.16", "13.9", "15.13",
                 "19.30"]


def list_unchecked(sections, checked):
    for sec in sections:
        rest = [n for n in TEXT if n.split(".")[0] == sec and n not in checked]
        print("\nSection %s, statements to check by reading (%d):" % (sec, len(rest)))
        for n in rest:
            print("  %s  %s" % (n, TEXT[n]))


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    sections = []
    if "--unchecked" in args:
        i = args.index("--unchecked")
        value = args[i + 1] if i + 1 < len(args) and re.match(r"^[0-9][0-9, ]*$", args[i + 1]) else ""
        sections = [s.strip() for s in value.split(",") if s.strip()]
        if not sections:  # no section named: every section
            sections = sorted({n.split(".")[0] for n in TEXT}, key=int)
        del args[i:i + (2 if value else 1)]
    cov = MAP["coverage"]
    checked = {n for n, v in cov.items() if v["status"] == "checked"} | set(CONFIG_CHECKS)
    if not args:  # --unchecked with no file: only the list
        print("O2A %s, %s. Formal model: non-normative." % (RELEASE["version"], RELEASE["released"]))
        print("This tool checks %d of the %d statements. The others need reading: events over time, sums, history, "
              "definitions and permissions." % (len(checked), len(cov)))
        list_unchecked(sections, checked)
        return 0
    path = args[0]
    try:
        text = io.open(path, encoding="utf-8").read()
    except UnicodeDecodeError:
        sys.exit("Cannot read %s: the file is not UTF-8 text." % path)
    except (IOError, OSError) as e:
        sys.exit("Cannot read %s: %s" % (path, e.strerror or e))
    try:
        data = json.loads(text) if path.lower().endswith(".json") else yaml.safe_load(text)
    except (ValueError, yaml.YAMLError) as e:
        sys.exit("%s is not valid %s: %s" % (path, "JSON" if path.lower().endswith(".json") else "YAML",
                                             " ".join(str(e).split())))
    if not isinstance(data, dict):
        sys.exit("The file must hold one object with lists such as organizations, unit_types and internal_nodes. "
                 "See examples/acme.yaml.")
    check_schema(data)
    ids, types = set(), {}
    collect_ids(data, ids)
    index_types(data, MAP["root"], types)
    check_references(data, MAP["root"], ids, types, "-")
    stopped = False
    try:
        check_configuration(data)
    except (AttributeError, KeyError, TypeError, ValueError):
        # a value of a shape the checks between objects did not expect; the schema has already reported it
        if not any(f[0] == "BREAKS" for f in findings):
            raise
        stopped = True

    print("O2A %s, %s. Formal model: non-normative." % (RELEASE["version"], RELEASE["released"]))
    print("file: %s\n" % path)
    for kind, refs, where, field, msg in findings:
        print("%-9s %-14s %s | %s | %s" % (kind, ", ".join(refs) or "-", where, field, msg))
    kinds = ("BREAKS", "LOCKED", "REFERENCE", "CHECK", "ID")
    counts = {k: sum(1 for f in findings if f[0] == k) for k in kinds}
    print("\n" + ", ".join("%d %s" % (counts[k], k) for k in kinds))
    if stopped:
        print("The checks between objects stopped early: a value has the wrong shape (see the BREAKS above). "
              "Correct it and run the tool again.")
    print("This tool checks %d of the %d statements. The others need reading: events over time, sums, history, "
          "definitions and permissions." % (len(checked), len(cov)))
    list_unchecked(sections, checked)
    return 1 if counts["BREAKS"] or counts["ID"] else 0


if __name__ == "__main__":
    sys.exit(main())
