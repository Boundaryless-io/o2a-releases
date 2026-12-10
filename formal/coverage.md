# Coverage

For each statement: whether the formal model checks it, renders it without checking it, or leaves it out, and where. *Checked*: the statement is a class, a field, a list of values or a rule of the model, and a file is checked against it; where there is nothing to break, as with an optional field, the statement is the structure itself. *Rendered, not checked*: the model writes it as a comment on the class that concerns it, because it ties several objects together or speaks of events over time. *Outside the model*: definitions, permissions and events that a picture of the data cannot show.

| Status | Statements |
|---|---|
| checked | 263 |
| rendered, not checked | 152 |
| outside the model | 88 |

## Section 1 · What is O2A, Nodes, Offerings and Contracts

| Statement | Status | Where |
|---|---|---|
| 1.1 | outside the model | about O2A itself (schema description and `see_also`) |
| 1.2 | outside the model | about O2A itself (schema description and `see_also`) |
| 1.3 | outside the model | about O2A itself: software architecture, API, storage engine and user interface are left to the implementation, and the model has no slot for them |

## Section 2 · Language, configuration, implementation, 

| Statement | Status | Where |
|---|---|---|
| 2.1 | checked | class `Configuration`, held by `Organization.configuration`: what the process decides; the process itself is an act over time |
| 2.2 | checked | class `ConfigurationArtifact`: `kind` is the defined area, `state` the governance rules; `Configuration.artifacts` |
| 2.3 | outside the model | about O2A itself: the schema holds rules and no organization's values, which sit in the example file |
| 2.4 | checked | enum `ValueKind`, a closed list of three kinds (not attached to any slot yet) |
| 2.5 | outside the model | definition (description of `AUTHORED`) |
| 2.6 | outside the model | definition (description of `RECORDED`) |
| 2.7 | outside the model | definition (description of `DERIVED`) |

## Section 3 · Configuration, 

| Statement | Status | Where |
|---|---|---|
| 3.1 | checked | enum `ConfigurationArtifactKind`, a closed list of seven values; `ConfigurationArtifact.kind` (required, single-valued) |
| 3.2 | checked | `ConfigurationArtifactKind.CA_UNITYP`; its content, Unit Types and hierarchy permissions, is in class `UnitType` |
| 3.3 | checked | `ConfigurationArtifactKind.CA_UNILIF`; its content, Node Lifecycle Stages per Unit Type, is in class `NodeLifecycleStage` |
| 3.4 | checked | `ConfigurationArtifactKind.CA_CUSNED`; `ConfigurationArtifact.customer_types` and `ConfigurationArtifact.needs` |
| 3.5 | checked | `ConfigurationArtifactKind.CA_OFFTAX`; its content, Offering Taxonomy Types, is in class `OfferingTaxonomyType` |
| 3.6 | checked | `ConfigurationArtifactKind.CA_PLMGMT`; its content, P&L objectives, is in class `PAndLObjective` |
| 3.7 | checked | `ConfigurationArtifactKind.CA_SHRSVC` and its content, `ConfigurationArtifact.shared_service_defaults` (class `SharedServiceDefaults`: the optional defaults of the three payment parameters, 10.15), with a rule that no other kind of artifact holds it |
| 3.8 | checked | `ConfigurationArtifactKind.CA_GTMACC` and its content, `ConfigurationArtifact.external_offering_stages` (the stages at which Nodes may offer to external Nodes; each stage belongs to one Unit Type), with a rule that no other kind of artifact holds it |
| 3.9 | checked | enum `ConfigurationGovernanceState`, a closed list of three values; `ConfigurationArtifact.state` (required, single-valued) |
| 3.10 | outside the model | definition (description of `DRAFT`) |
| 3.11 | rendered, not checked | comment in `ConfigurationArtifact`: what a Draft does not unlock lies in other artifacts |
| 3.12 | outside the model | definition (description of `VALIDATED`) |
| 3.13 | rendered, not checked | comment in `ConfigurationArtifact`: needs the history of states |
| 3.14 | rendered, not checked | comment in `ConfigurationArtifact`: ties the states of different artifacts |
| 3.15 | rendered, not checked | comment in `ConfigurationArtifact`; the dependency is also in the descriptions of `CA_CUSNED` and `CA_UNITYP` |
| 3.16 | rendered, not checked | comment in `ConfigurationArtifact`; also in the description of `CA_OFFTAX` |
| 3.17 | rendered, not checked | comment in `ConfigurationArtifact`; also in the description of `CA_UNILIF` |
| 3.18 | rendered, not checked | comment in `ConfigurationArtifact`; also in the description of `CA_PLMGMT`; enum `EffectiveCAUNILIFBasis` names the two forms of the basis |
| 3.19 | rendered, not checked | comment in `ConfigurationArtifact`; also in the description of `CA_SHRSVC` |
| 3.20 | rendered, not checked | comment in `ConfigurationArtifact`; also in the description of `CA_GTMACC` and in enum `EffectiveCAUNILIFBasis` |
| 3.21 | checked | `ConfigurationArtifactKind.CA_UNILIF`; the stages and their Unit Type are in `NodeLifecycleStage.unit_type` |
| 3.22 | rendered, not checked | comment in `Configuration`: ties the Unit Types of CA-UNITYP to the stages of CA-UNILIF |
| 3.23 | outside the model | permission: no rule requires a CA-UNILIF (`EffectiveCAUNILIFBasis.EXPLICIT`) |
| 3.24 | rendered, not checked | comment in `Configuration`: the implicit stage depends on the state of CA-UNITYP, and which stage it is stays open (`EffectiveCAUNILIFBasis.IMPLICIT`) |
| 3.25 | rendered, not checked | comment in `Configuration`: unlocking ties artifacts together |
| 3.26 | rendered, not checked | comment in `Configuration`: an explicit CA-UNILIF in Draft is an artifact in the list and an omitted one is absent, but what follows for unlocking ties artifacts together |
| 3.27 | outside the model | about O2A itself: the premise behind Customer types and Needs |
| 3.28 | outside the model | definition |
| 3.29 | checked | `ConfigurationArtifact.customer_types`, with a rule that no other kind of artifact holds them; class `CustomerType` |
| 3.30 | checked | `ConfigurationArtifact.needs`, with a rule that no other kind of artifact holds them; class `Need` |
| 3.31 | checked | `Need.customer_type` (optional, single-valued) |
| 3.32 | checked | the slots and rules of 3.29 and 3.30; the reference from the Offering graph is with the classes of the page Offerings & Composition |
| 3.33 | outside the model | about O2A itself: no slot holds an individual account, which is an external Node (class `ExternalNode`) |
| 3.34 | checked | enum `MinimallyRequiredConfigurationBasis`, a closed list of four values (in OWL their kinds become its subclasses) |
| 3.35 | rendered, not checked | `Organization.operational`; comment in `Configuration`: ties the states of four artifacts |
| 3.36 | rendered, not checked | comment in `Configuration`: ties objects of several pages and the order of events |
| 3.37 | rendered, not checked | comment in `Configuration`: ties the artifact to shared-service Offerings |
| 3.38 | outside the model | left to the implementation: whether access to external buyers needs governance is the organization's call |

## Section 4 · Nodes, The organization

| Statement | Status | Where |
|---|---|---|
| 4.1 | checked | class `Node` (abstract: every Node is an `InternalNode` or an `ExternalNode`) |
| 4.2 | outside the model | definition: an open list of what a Node can represent |
| 4.3 | outside the model | permission |
| 4.4 | checked | `Node.employee_headcount` (optional, at least 0) |
| 4.5 | rendered, not checked | comment in `Node`: no attribute tells a natural person from an organizational group |
| 4.6 | checked | `Organization.root` (required) |
| 4.7 | checked | `Organization.root` (required, single-valued) |
| 4.8 | checked | `Root` is_a `InternalNode`, which is_a `Node` |
| 4.9 | checked | `Root`: `none_of` forbids `parent`; a Node without an explicit parent is a direct child of Root (`InternalNode.parent`) |
| 4.10 | rendered, not checked | comment in `InternalNode`: `parent` is single-valued (a tree), but a cycle shows only in the whole tree |
| 4.11 | checked | `Root`: `none_of` forbids `parent` |
| 4.12 | checked | `InternalNode.parent` (optional; the default, a direct child of Root, is in its description) |
| 4.13 | checked | classes `InternalNode` and `ExternalNode`, both is_a `Node`: the class of a Node says whether it is internal or external, with no separate flag |
| 4.14 | checked | `ExternalNode` has no `parent` slot (closed class) |
| 4.15 | checked | the range of `InternalNode.parent` is `InternalNode` |
| 4.16 | checked | `Root` is_a `InternalNode`: Root is internal by its class |

## Section 5 · Nodes, Unit Types and archetypes

| Statement | Status | Where |
|---|---|---|
| 5.1 | checked | class `UnitType` |
| 5.2 | checked | `InternalNode.unit_type` (required, single-valued) |
| 5.3 | checked | `InternalNode.unit_type` (range `UnitType`, the Unit Types configured in CA-UNITYP) |
| 5.4 | checked | `ExternalNode` has no `unit_type` slot (closed class) |
| 5.5 | checked | `InternalNode.parent` (optional) |
| 5.6 | checked | `HierarchyPermission.may_contain_children` (required) |
| 5.7 | checked | `HierarchyPermission.may_have_parent` (required) |
| 5.8 | rendered, not checked | comment in `InternalNode`: ties a parent link to the Parent's Unit Type |
| 5.9 | rendered, not checked | comment in `InternalNode`: ties a parent link to the Node's own Unit Type |
| 5.10 | rendered, not checked | comment in `InternalNode`: the same ties when Root is the Parent by default |
| 5.11 | checked | enum `NodeArchetype` |
| 5.12 | checked | `UnitType.node_archetype` (required, single-valued) |
| 5.13 | checked | the archetype is read through `InternalNode.unit_type`; a Node has no archetype slot of its own |
| 5.14 | outside the model | permission |
| 5.15 | checked | enum `NodeArchetype`, a closed list of five values |
| 5.16 | outside the model | definition (description of `CORE`) |
| 5.17 | outside the model | definition (description of `SUPPORTING`) |
| 5.18 | outside the model | definition (description of `GENERIC`) |
| 5.19 | checked | `NodeArchetype.UNSPECIFIED`; `UnitType.node_archetype` is required, so the fallback is explicit |
| 5.20 | outside the model | definition: no rule depends on these four values |
| 5.21 | outside the model | permission |
| 5.22 | checked | `CONTAINER` is a value of `NodeArchetype`; Parent is the relation `InternalNode.parent` |
| 5.23 | rendered, not checked | comment in `InternalNode`: the limit itself is 5.24 and 5.25 |
| 5.24 | rendered, not checked | comment in `InternalNode`: ties the owner of an Offering to the archetype of its Unit Type |
| 5.25 | rendered, not checked | comment in `InternalNode`: ties a Purchase role to the archetype of the seller's Unit Type |
| 5.26 | outside the model | permission |

## Section 6 · Nodes, External Nodes

| Statement | Status | Where |
|---|---|---|
| 6.1 | outside the model | permission |
| 6.2 | outside the model | permission |
| 6.3 | outside the model | permission |
| 6.4 | checked | `ExternalNode.customer_type` (optional, single-valued) |
| 6.5 | checked | `ExternalBuyer.customer_type` (required); that the external buyer of a Purchase is recorded as an `ExternalBuyer` is a comment in `ExternalBuyer` |
| 6.6 | outside the model | permission |
| 6.7 | outside the model | definition |
| 6.8 | rendered, not checked | comment in `CustomerType`: removal is an act over time |

## Section 7 · Nodes, Change over time

| Statement | Status | Where |
|---|---|---|
| 7.1 | rendered, not checked | comment in `Root`: needs the history of the organization |
| 7.2 | checked | `Root.unit_type` (required, from `InternalNode`) |
| 7.3 | checked | `Root`: `none_of` forbids `terminated`, which is written only when true (a rule in the merged model) |
| 7.4 | checked | `InternalNode.lifecycle_stage` (required, single-valued) |
| 7.5 | rendered, not checked | comment in `InternalNode`: ties two references of the Node |
| 7.6 | checked | `NodeLifecycleStage`: a free `name` and its `unit_type`, with no enum, no order and no transitions |
| 7.7 | outside the model | event over time |
| 7.8 | outside the model | event over time |
| 7.9 | outside the model | permission: ownership and investment do not depend on the hierarchy |

## Section 8 · Offerings & Composition, Offerings

| Statement | Status | Where |
|---|---|---|
| 8.1 | checked | `Offering` (abstract; every Offering is an `OrdinaryOffering`, a `SharedServiceOffering` or an `ExternalOffering`) |
| 8.2 | checked | `Offering.owner`; required on `SharedServiceOffering` and `ExternalOffering`; a `Bundle` names none (11.29) |
| 8.3 | outside the model | permission (the link is an Addresses `Relation`, 11.21) |
| 8.4 | outside the model | permission (no Addresses `Relation` is required) |
| 8.5 | checked | `OrdinaryOffering.owner` has range `InternalNode`, with `Bundle` excepted by its own rule (11.29); that the owner is eligible (its Unit Type listed in the taxonomy, 8.13; Container Unit Types, 5.24): `OrdinaryOffering` comments, checked by the kit's check.py |
| 8.6 | checked | `ExternalOffering`, `owner` required; that the owner is external: comments |
| 8.7 | checked | `OrdinaryOffering`, sibling of `SharedServiceOffering` and `ExternalOffering` under the abstract `Offering` |
| 8.8 | checked | `OrdinaryOffering.owner` has range `InternalNode`, so an external Node owns no ordinary Offering |
| 8.9 | checked | `Offering.external_sale_mark` |
| 8.10 | checked | `Offering.external_sale_mark` is a flag apart from the class of the Offering and of its owner |
| 8.11 | checked | `OfferingTaxonomyType` |
| 8.12 | checked | `OrdinaryOffering.taxonomy_type`, `OrdinaryOffering.equation` (both required) |
| 8.13 | checked | `OfferingTaxonomyType.selling_unit_types` (optional: Root's Unit Type need not be listed); that an owner's Unit Type is listed: comments |
| 8.14 | checked | enum `OfferingArchetype`; `OfferingTaxonomyType.archetype` optional |
| 8.15 | checked | rules of `OfferingTaxonomyType` (default_equation) and `ExternalOffering` (equation); suggested defaults only in the descriptions of `OfferingArchetype` |
| 8.16 | checked | `OfferingTaxonomyType.archetype` (optional, one value) |
| 8.17 | checked | no rule applies without an archetype (`OfferingTaxonomyType`) |

## Section 9 · Offerings & Composition, Billable Interfaces

| Statement | Status | Where |
|---|---|---|
| 9.1 | checked | enum `BusinessEquation` |
| 9.2 | checked | `BillableInterface`, held by its Offering; `BillableInterfaceVersion.equation` (one), `.terms` |
| 9.3 | checked | `InterfaceTerms` |
| 9.4 | checked | `BillableInterfaceVersion.billing_period` (required) |
| 9.5 | checked | enum `BillingPeriod` |
| 9.6 | rendered, not checked | `BillableInterface` comments (a computed amount) |
| 9.7 | checked | `OrdinaryOffering` has no price, fee, rate, tier or SLA slot (closed class); they are on `BillableInterfaceVersion` |
| 9.8 | checked | `SLA` (at least one metric), `SLAMetric` (metric, level, measurement_source), `BillableInterfaceVersion.sla` |
| 9.9 | checked | `Oracle`; `SLAMetric.measurement_source`; `Measurement.oracle` |
| 9.10 | checked | `Measurement` (oracle and value required) |
| 9.11 | checked | class `OrdinaryBillableInterface`, whose versions are `OrdinaryBillableInterfaceVersion` with `sla` required; `OrdinaryOffering.billable_interface` uses it |
| 9.12 | checked | `BillableInterfaceVersion`: equation, terms, billing_period, valid_from required; valid_until, sla |
| 9.13 | rendered, not checked | `BillableInterfaceVersion` comments (history of versions) |
| 9.14 | checked | equation, offering_unit, terms, billing_period and sla are slots of `BillableInterfaceVersion` only |
| 9.15 | checked | `BillableInterface.effective_version` (one value); that it is one of the versions: comments |
| 9.16 | checked | `OrdinaryOffering.billable_interface` (one value) |
| 9.17 | checked | enum `BusinessEquation` (fourteen values, closed), enum `Family` (six) |
| 9.18 | outside the model | definition |
| 9.19 | checked | `Family.METERED_USAGE`; its three equations name the family |
| 9.20 | rendered, not checked | `InterfaceTerms` comments; parameter `unit_rate` |
| 9.21 | rendered, not checked | `InterfaceTerms` comments; parameters `pricing_bands` (`PricingBand`), `excess_rate` |
| 9.22 | rendered, not checked | `InterfaceTerms` comments; parameter `volume_thresholds` (`VolumeThreshold`) |
| 9.23 | checked | `Family.ACCESS_PER_PERIOD`; its four equations name the family |
| 9.24 | rendered, not checked | `InterfaceTerms` comments; parameter `fixed_fee` |
| 9.25 | checked | rule of `BillableInterfaceVersion` (Per seat: terms.seat_count_basis), enum `SeatCountBasis`; parameter `seat_rate`; the formula: `InterfaceTerms` comments |
| 9.26 | rendered, not checked | `InterfaceTerms` comments; parameter `plans` (`PlanFee`) |
| 9.27 | rendered, not checked | `InterfaceTerms` comments; parameters `base_amount`, `parameters` (`ParameterCoefficient`) |
| 9.28 | checked | `Family.HYBRID`; Two part tariff names the family |
| 9.29 | rendered, not checked | `InterfaceTerms` comments; parameters `fixed_fee`, `unit_rate` |
| 9.30 | checked | `Family.COST_BASED`; Cost pass through names the family |
| 9.31 | rendered, not checked | `InterfaceTerms` comments; parameter `markup_percent` |
| 9.32 | rendered, not checked | `InterfaceTerms` comments; parameter `markup_percent` |
| 9.33 | checked | `Family.WORK_AND_DELIVERY`; its three equations name the family |
| 9.34 | rendered, not checked | `InterfaceTerms` comments; parameters `role_rates` (`RoleRate`), `markup_percent` |
| 9.35 | rendered, not checked | `InterfaceTerms` comments; parameter `scopes` (`ScopePrice`) |
| 9.36 | rendered, not checked | `InterfaceTerms` comments; parameters `outcome`, `price_per_outcome` |
| 9.37 | rendered, not checked | `InterfaceTerms` comments; `Measurement.measures` names the outcome |
| 9.38 | checked | `Family.INTERMEDIATION`; its two equations name the family |
| 9.39 | outside the model | definition |
| 9.40 | checked | `ReferencedTransaction` (buyer, purchase, seller_offering, amount required) |
| 9.41 | rendered, not checked | `ReferencedTransaction` comments (`occurred_on` holds the time) |
| 9.42 | checked | `ReferencedTransaction.purchase` (one, required); counted only once: comments |
| 9.43 | rendered, not checked | `InterfaceTerms` comments; parameter `fee_per_transaction` |
| 9.44 | rendered, not checked | `InterfaceTerms` comments; parameter `take_percent` |
| 9.45 | checked | rule of `BillableInterfaceVersion` (Percentage take: terms.take_application), enum `TakeApplication` |
| 9.46 | rendered, not checked | `InterfaceTerms` comments; the two options in enum `TakeApplication` |
| 9.47 | rendered, not checked | `ReferencedTransaction` comments |
| 9.48 | rendered, not checked | `ReferencedTransaction` comments |
| 9.49 | outside the model | definition |
| 9.50 | checked | `BillableInterfaceVersion.offering_unit` |
| 9.51 | checked | rule of `BillableInterfaceVersion` |
| 9.52 | checked | three rules of `BillableInterfaceVersion` (terms.scopes, terms.outcome, terms.parameters) |
| 9.53 | rendered, not checked | `InterfaceTerms` comments |
| 9.54 | checked | `offering_unit` is a string of `BillableInterfaceVersion`, apart from the class `UnitType` |
| 9.55 | checked | `OfferingTaxonomyType.default_equation` (required) and the nine rules on it |
| 9.56 | rendered, not checked | `OrdinaryOffering` comments |
| 9.57 | checked | `EquationChange` (five required slots), `OrdinaryOffering.equation_changes`; within the permitted set: comments |
| 9.58 | outside the model | event over time |
| 9.59 | checked | rules of `OfferingTaxonomyType` and `ExternalOffering`; `OfferingArchetype.PROFESSIONAL_SERVICE` |
| 9.60 | checked | rules of `OfferingTaxonomyType` and `ExternalOffering`; `OfferingArchetype.MANAGED_SERVICE` |
| 9.61 | checked | rules of `OfferingTaxonomyType` and `ExternalOffering`; `OfferingArchetype.INFRASTRUCTURE_CAPACITY` |
| 9.62 | checked | rules of `OfferingTaxonomyType` and `ExternalOffering`; `OfferingArchetype.BUILDING_BLOCK` |
| 9.63 | checked | rules of `OfferingTaxonomyType` and `ExternalOffering`; `OfferingArchetype.ENABLING_PLATFORM` |
| 9.64 | checked | rules of `OfferingTaxonomyType` and `ExternalOffering`; `OfferingArchetype.APPLICATION` |
| 9.65 | checked | rules of `OfferingTaxonomyType` and `ExternalOffering`; `OfferingArchetype.API_TOKEN_METERED` |
| 9.66 | checked | rules of `OfferingTaxonomyType` and `ExternalOffering`; `OfferingArchetype.DATA_PRODUCT` |
| 9.67 | checked | rules of `OfferingTaxonomyType` and `ExternalOffering`; `OfferingArchetype.BROKER_MARKETPLACE` |

## Section 10 · Offerings & Composition, Shared services, the life of an Offering and external Offerings

| Statement | Status | Where |
|---|---|---|
| 10.1 | checked | `SharedServiceOffering` |
| 10.2 | checked | `SharedServiceOffering.owner` (required) |
| 10.3 | checked | `UnitType.may_provide_shared_services` (required) |
| 10.4 | rendered, not checked | `SharedServiceOffering` comments |
| 10.5 | checked | `SharedServiceOffering.owner` has range `InternalNode` |
| 10.6 | checked | `ConsumingNode`, `SharedServiceOffering.consuming_nodes` |
| 10.7 | checked | `SharedServiceOffering` has no taxonomy_type, archetype, equation or billable_interface (closed class) |
| 10.8 | rendered, not checked | `SharedServiceOffering` comments |
| 10.9 | checked | `SharedServiceOffering.payment_model` (required), enum `PaymentModel` |
| 10.10 | rendered, not checked | `SharedServiceOffering` comments; parameter `revenue_percent` |
| 10.11 | rendered, not checked | `SharedServiceOffering` comments; parameter `amount_per_employee` |
| 10.12 | rendered, not checked | `SharedServiceOffering` comments; parameter `fixed_amount` |
| 10.13 | checked | `SharedServiceOffering.charge_period` (required); `SharedServiceCharge.period` |
| 10.14 | rendered, not checked | `SharedServiceOffering` comments |
| 10.15 | checked | `SharedServiceOffering.payment_model` required, with no default; the defaults are `ConfigurationArtifact.shared_service_defaults`, which names no payment model |
| 10.16 | rendered, not checked | `SharedServiceOffering` comments |
| 10.17 | checked | `ConsumingNode.payer` (required), enum `PayerKind` |
| 10.18 | checked | `ConsumingNode.node`, `SharedServiceCharge.consuming_node` and `SharedServiceCharge.payer` have range `InternalNode` |
| 10.19 | rendered, not checked | `ConsumingNode` comments |
| 10.20 | checked | `SharedServiceCharge.consuming_node` (required) |
| 10.21 | rendered, not checked | `SharedServiceCharge` comments |
| 10.22 | outside the model | permission |
| 10.23 | checked | enum `OfferingState`, `Offering.state` (required) |
| 10.24 | rendered, not checked | `Offering` comments (history of states) |
| 10.25 | rendered, not checked | `Offering` comments (history of states) |
| 10.26 | rendered, not checked | `OrdinaryOffering` comments |
| 10.27 | checked | rules of `OrdinaryOffering` and `ExternalOffering` (Active: billable_interface), `BillableInterface.versions` (at least one) |
| 10.28 | rendered, not checked | `Offering` comments |
| 10.29 | rendered, not checked | `Offering` comments (history) |
| 10.30 | outside the model | definition |
| 10.31 | checked | `ExternalOffering.billable_interface`; `BillableInterfaceVersion.sla` optional |
| 10.32 | checked | `ExternalOffering.archetype`, `.equation` (required) and nine rules |
| 10.33 | checked | `ExternalOffering` has no taxonomy_type (closed class) |

## Section 11 · Offerings & Composition, Composition

| Statement | Status | Where |
|---|---|---|
| 11.1 | outside the model | definition |
| 11.2 | outside the model | definition |
| 11.3 | checked | `Relation` (relation_type, source, target_offering, target_need) and four rules |
| 11.4 | checked | enum `RelationType` (eight values, closed) |
| 11.5 | checked | enum `Plane` (five values); each `RelationType` value names its plane |
| 11.6 | checked | `RelationType` values DEPENDS_ON, COMPOSES_INTO, INSTANCE_OF, AGGREGATES |
| 11.7 | checked | `Relation.source`, `.target_offering`; `RelationType.DEPENDS_ON` |
| 11.8 | checked | `RelationType.COMPOSES_INTO`, `Bundle.components`; that the target is a Bundle: `Relation` comments |
| 11.9 | checked | `Relation.multiplicity` (at least 1) and the rule of Instance Of |
| 11.10 | checked | `RelationType.AGGREGATES`; `Relation.source`, `.target_offering` |
| 11.11 | outside the model | definition |
| 11.12 | checked | rule of `Relation` (Depends On: sense), enum `Sense` |
| 11.13 | outside the model | definition |
| 11.14 | rendered, not checked | `Relation` comments |
| 11.15 | checked | `Relation.marked_required`, written only when true; rule in `Relation`: only a prerequisite can be marked required |
| 11.16 | rendered, not checked | `Offering` comments |
| 11.17 | checked | two rules of `Relation` (a sense only with Depends On, a multiplicity only with Instance Of) |
| 11.18 | checked | `RelationType.SUBSTITUTABLE`, `Plane.ALTERNATIVE` |
| 11.19 | checked | `RelationType.COMPLEMENTS`, `Plane.COMMERCIAL` |
| 11.20 | checked | `RelationType.REPLACES`, `Plane.LIFECYCLE` |
| 11.21 | checked | `RelationType.ADDRESSES`, `Plane.DEMAND`; rules: only Addresses has a target_need |
| 11.22 | checked | `Connection` (relation_type required; other_end_type, sense, marked_required) and its rule |
| 11.23 | checked | `OfferingTaxonomy.types` |
| 11.24 | rendered, not checked | `OfferingTaxonomyType` comments |
| 11.25 | checked | `Bundle` is_a `OrdinaryOffering` is_a `Offering` |
| 11.26 | checked | `Bundle.components` (at least two) |
| 11.27 | outside the model | permission |
| 11.28 | checked | `Bundle` inherits taxonomy_type and equation (required) and billable_interface |
| 11.29 | checked | rule in `Bundle`: with its components, a Bundle names no `owner` (JSON Schema; SHACL and OWL do not run rules) |
| 11.30 | rendered, not checked | `Bundle` comments |
| 11.31 | outside the model | permission |
| 11.32 | rendered, not checked | `Bundle` comments |
| 11.33 | checked | `OfferingArchetype.BUNDLE`, which no rule limits |
| 11.34 | outside the model | permission |
| 11.35 | checked | `OfferingArchetype.BUNDLE` is a value only; components exist only on `Bundle` |
| 11.36 | outside the model | permission |
| 11.37 | outside the model | event over time |
| 11.38 | rendered, not checked | `Bundle` comments |
| 11.39 | outside the model | event over time |
| 11.40 | outside the model | event over time |
| 11.41 | checked | `Relation.start_date` (required), `.end_date` |
| 11.42 | rendered, not checked | `Relation` comments (history) |
| 11.43 | rendered, not checked | `Relation` comments |
| 11.44 | rendered, not checked | `Bundle` comments |
| 11.45 | outside the model | event over time |
| 11.46 | rendered, not checked | `Bundle` comments |
| 11.47 | checked | `ComposedCost` (offering, period, inputs as `SuppliedInput`); the calculation: comments |
| 11.48 | rendered, not checked | `ComposedCost` comments |
| 11.49 | rendered, not checked | `ComposedCost` comments |
| 11.50 | rendered, not checked | `ComposedCost` comments |
| 11.51 | rendered, not checked | `ComposedCost` comments |
| 11.52 | rendered, not checked | `ComposedCost` comments |
| 11.53 | rendered, not checked | `ComposedCost` comments |
| 11.54 | outside the model | definition (realized cost is on the page Payments, equity and results) |
| 11.55 | outside the model | definition |
| 11.56 | checked | `NeedCoverage` |
| 11.57 | checked | `NeedCoverage.reading_time` (required); its inputs are `Need` and the dated Addresses `Relation` |
| 11.58 | checked | `NeedCoverageLine.result` (enum `CoverageResult`) and its two rules; `NeedCoverageLine.covering_offerings`, when written, names at least one Offering; whether an Addresses Relation holds at t: `NeedCoverage` comments |
| 11.59 | rendered, not checked | `NeedCoverage` comments |
| 11.60 | checked | `CoveringOffering.state`; that a Retired Offering still covers: `NeedCoverage` comments |
| 11.61 | rendered, not checked | `NeedCoverage` and `ExternalOffering` comments |

## Section 12 · Contracts, Every Contract

| Statement | Status | Where |
|---|---|---|
| 12.1 | checked | Contract, Contract.parties |
| 12.2 | checked | Contract |
| 12.3 | checked | Contract.terms |
| 12.4 | checked | Contract.parties |
| 12.5 | checked | Contract.parties |
| 12.6 | checked | Contract.state |
| 12.7 | checked | JointVenture (rule), ContractState |
| 12.8 | checked | ContractState |
| 12.9 | checked | ContractState |
| 12.10 | rendered, not checked | comments of `Contract` |
| 12.11 | checked | Purchase.state |
| 12.12 | checked | Purchase.state, Purchase (rule) |
| 12.13 | checked | RevenueSplit.state |
| 12.14 | checked | Investment.state |
| 12.15 | outside the model | event over time, definition or permission |
| 12.16 | rendered, not checked | comments of `Contract` |
| 12.17 | checked | Contract.cancellation, Contract (rule), Purchase (rule), Cancellation |
| 12.18 | checked | Contract.cancellation, Contract (rule), Cancellation |
| 12.19 | checked | Contract.milestones, Milestone |
| 12.20 | checked | Milestone, Milestone.condition |
| 12.21 | checked | Milestone |
| 12.22 | checked | Milestone.state |
| 12.23 | checked | Milestone.state, Milestone (rule) |
| 12.24 | checked | Milestone.accepted_at, Milestone (rule) |

## Section 13 · Contracts, Purchases

| Statement | Status | Where |
|---|---|---|
| 13.1 | checked | Purchase, Purchase.offering |
| 13.2 | checked | Purchase.buyer |
| 13.3 | checked | Purchase.seller |
| 13.4 | rendered, not checked | comments of `Purchase` |
| 13.5 | rendered, not checked | comments of `Purchase` |
| 13.6 | rendered, not checked | comments of `Purchase` |
| 13.7 | outside the model | event over time, definition or permission |
| 13.8 | outside the model | event over time, definition or permission |
| 13.9 | checked | Purchase.equation, Purchase (rule), Milestone.scope |
| 13.10 | checked | Purchase (rule), Milestone.scope |
| 13.11 | outside the model | event over time, definition or permission |
| 13.12 | checked | Purchase.equation, Purchase (rule) |

## Section 14 · Contracts, Revenue Splits

| Statement | Status | Where |
|---|---|---|
| 14.1 | outside the model | event over time, definition or permission |
| 14.2 | checked | Share, Share.destination_node, RevenueSplit, RevenueSplit.sources |
| 14.3 | outside the model | event over time, definition or permission |
| 14.4 | checked | Share, RevenueSplit, RevenueSplit.shares |
| 14.5 | rendered, not checked | comments of `RevenueSplit` |
| 14.6 | outside the model | event over time, definition or permission |
| 14.7 | checked | Share.destination_node |
| 14.8 | checked | RevenueSplit, RevenueSplit.variant, RevenueSplit (rule) |
| 14.9 | checked | RevenueSplit.ends_on |
| 14.10 | rendered, not checked | comments of `RevenueSplit` |
| 14.11 | checked | RevenueSplit (rule) |
| 14.12 | checked | JointVenture, JointVenture.contract_node, JointVenture (rule) |
| 14.13 | checked | Contract.tags |
| 14.14 | checked | Contract.tags |
| 14.15 | outside the model | event over time, definition or permission |
| 14.16 | outside the model | event over time, definition or permission |
| 14.17 | outside the model | event over time, definition or permission |
| 14.18 | checked | RevenueSplit.tag_filter |
| 14.19 | outside the model | event over time, definition or permission |
| 14.20 | rendered, not checked | comments of `RevenueSplit` |
| 14.21 | checked | RevenueSplit.tag_filter |
| 14.22 | outside the model | event over time, definition or permission |
| 14.23 | outside the model | event over time, definition or permission |
| 14.24 | outside the model | event over time, definition or permission |
| 14.25 | outside the model | event over time, definition or permission |
| 14.26 | rendered, not checked | comments of `RevenueSplit` |
| 14.27 | rendered, not checked | comments of `RevenueSplit` |
| 14.28 | rendered, not checked | comments of `RevenueSplit` |
| 14.29 | outside the model | event over time, definition or permission |
| 14.30 | checked | RevenueSplit.sources, RevenueSplit.integral_source |
| 14.31 | checked | RevenueSplit.integral_source |
| 14.32 | rendered, not checked | comments of `RevenueSplit` |
| 14.33 | outside the model | event over time, definition or permission |
| 14.34 | checked | RevenueSplit (rule) |

## Section 15 · Contracts, Joint Ventures

| Statement | Status | Where |
|---|---|---|
| 15.1 | checked | JointVenture.contract_node |
| 15.2 | checked | JointVenture.contract_node |
| 15.3 | outside the model | event over time, definition or permission |
| 15.4 | outside the model | event over time, definition or permission |
| 15.5 | outside the model | event over time, definition or permission |
| 15.6 | rendered, not checked | comments of `JointVenture` |
| 15.7 | rendered, not checked | comments of `JointVenture` |
| 15.8 | checked | JointVenture |
| 15.9 | checked | JointVenture.unit_type |
| 15.10 | checked | JointVenture.parent |
| 15.11 | outside the model | event over time, definition or permission |
| 15.12 | outside the model | event over time, definition or permission |
| 15.13 | checked | RevenueSplit (rule), JointVenture.constructors |
| 15.14 | checked | JointVenture.cap_table_allocation |
| 15.15 | checked | JointVenture.cap_table_allocation |
| 15.16 | checked | JointVenture.cap_table_allocation |
| 15.17 | rendered, not checked | comments of `JointVenture` |
| 15.18 | rendered, not checked | comments of `JointVenture` |
| 15.19 | rendered, not checked | comments of `JointVenture` |
| 15.20 | checked | JointVenture.retains_revenue |
| 15.21 | checked | JointVenture.retains_revenue |
| 15.22 | outside the model | event over time, definition or permission |
| 15.23 | outside the model | event over time, definition or permission |
| 15.24 | rendered, not checked | comments of `RevenueSplit` |
| 15.25 | outside the model | event over time, definition or permission |
| 15.26 | outside the model | event over time, definition or permission |

## Section 16 · Contracts, Investments

| Statement | Status | Where |
|---|---|---|
| 16.1 | checked | Investment, Investment.investee |
| 16.2 | checked | Investment.investors |
| 16.3 | checked | Investment.investee |
| 16.4 | rendered, not checked | comments of `Investment` |
| 16.5 | rendered, not checked | comments of `Investment` |
| 16.6 | checked | Investment.resulting_cap_table, Investment (rule) |
| 16.7 | outside the model | event over time, definition or permission |
| 16.8 | outside the model | event over time, definition or permission |
| 16.9 | outside the model | event over time, definition or permission |
| 16.10 | outside the model | event over time, definition or permission |
| 16.11 | checked | Investment.disbursements, Disbursement |
| 16.12 | checked | Disbursement.periods, Disbursement.period_type, Disbursement (rule) |
| 16.13 | checked | Disbursement.investor_parts, InvestorPart |
| 16.14 | rendered, not checked | comments of `Investment` |
| 16.15 | checked | Investment.disbursements |
| 16.16 | checked | Disbursement, Disbursement.release_date, Disbursement.release_milestone |
| 16.17 | checked | Disbursement.release_milestone |
| 16.18 | outside the model | event over time, definition or permission |
| 16.19 | outside the model | event over time, definition or permission |
| 16.20 | checked | Milestone.effects |
| 16.21 | checked | Milestone.effects |
| 16.22 | checked | RevenueSplit (rule) |
| 16.23 | checked | Purchase (rule) |
| 16.24 | rendered, not checked | comments of `Contract` |

## Section 17 · Payments, equity and results, Wallets and costs

| Statement | Status | Where |
|---|---|---|
| 17.1 | checked | `Organization.unit_of_account` (required, single-valued); class `UnitOfAccount` |
| 17.2 | checked | class `Wallet`; `Wallet.owner` has range `InternalNode`; rules in `Wallet`: a default or Offering Wallet names its `owner`, a Bundle Wallet names none |
| 17.3 | checked | class `Payment` (`amount`, `from_wallet`, `to_wallet`); `any_of` on `PurchasePayment`, `DirectTransfer` and `Loan`; `to_wallet` required on `ManualSale`, `from_wallet` required on `RoutedAmount` |
| 17.4 | rendered, not checked | comment in `Wallet`: one default Wallet per internal Node and one Offering Wallet per Offering tie different objects; a rule in `Wallet` makes an Offering Wallet name its `offering` |
| 17.5 | rendered, not checked | comment in `Wallet`: ties the owner of the Wallet to the owner of its Offering |
| 17.6 | checked | `WalletKind.BUNDLE_WALLET`; rule in `Wallet`: a Bundle Wallet names its `offering`; that it is a Bundle is a comment in `Wallet` |
| 17.7 | checked | `Wallet.owner` has range `InternalNode`, so no Wallet belongs to an external Node |
| 17.8 | outside the model | permission (description of `Wallet`: the model records payments, not balances) |
| 17.9 | checked | enum `CostKind` (`OFFERING_COGS`, `GENERAL_COGS`) |
| 17.10 | checked | `CostKind.OFFERING_COGS`; rule in `DirectCost`: Offering COGS names its `offering` |
| 17.11 | checked | `CostKind.GENERAL_COGS`; rule in `DirectCost`: General COGS names no `offering`; the general pool is a comment in `PAndL` (19.10) |
| 17.12 | checked | `CostKind.FIXED_COST`; `DirectCost.offering` (optional); that the Offering is the Node's own is a comment in `DirectCost` |
| 17.13 | checked | `DirectCost.kind` and `CostReading.kind` are single-valued |
| 17.14 | checked | `CapexMark` is a mark apart from `kind`, which stays required |
| 17.15 | checked | class `DirectCost` |
| 17.16 | checked | `DirectCost.node` (required, single-valued) |
| 17.17 | rendered, not checked | comment in `PAndL`: a reading of sales |
| 17.18 | outside the model | definition (description of `CapexMark`) |
| 17.19 | checked | `DirectCost.capex_mark`; `Purchase.capex_mark`; that only an internal Node marks is a comment in `CapexMark` |
| 17.20 | checked | `CapexMark.depreciation_years` (optional, at least 1) |
| 17.21 | outside the model | left to the implementation |
| 17.22 | rendered, not checked | comment in `CapexMark`: the parts in a period and their sum |

## Section 18 · Payments, equity and results, Payments

| Statement | Status | Where |
|---|---|---|
| 18.1 | rendered, not checked | comment in `PurchasePayment`: ties `to_wallet` to the Offering of the Purchase |
| 18.2 | rendered, not checked | comment in `PurchasePayment`: recorded once ties different records; the two readings are the comment 17.17 in `PAndL` |
| 18.3 | checked | `Purchase.cost_reading` (optional, without it the cost is a Fixed Cost); class `CostReading` |
| 18.4 | checked | `CostReading.offering` (optional, single-valued); rules in `CostReading`: an Offering COGS reading names one, a General COGS reading names none |
| 18.5 | rendered, not checked | comment in `CostReading`: ties the Offering to the buyer and to the Offering sold |
| 18.6 | checked | `PurchasePayment.cost_reading`; that each payment records one and keeps it is a comment in `PurchasePayment` |
| 18.7 | checked | `PurchasePayment.capex_mark`; that a later change does not rewrite it is a comment in `PurchasePayment` |
| 18.8 | checked | `Payment.from_wallet` and `Payment.to_wallet`: the side of an external Node has none; `RoutedAmount.to_node`; the tie to the external Node is a comment in `Payment` |
| 18.9 | rendered, not checked | comment in `Wallet`: ties Wallets and payments to an external Offering |
| 18.10 | rendered, not checked | comment in `PAndL`: a reading rule |
| 18.11 | rendered, not checked | comment in `PAndL`: a reading rule |
| 18.12 | rendered, not checked | comment in `DirectCost`: recorded once ties different records |
| 18.13 | rendered, not checked | comment in `DirectCost`: paid once ties different records |
| 18.14 | checked | class `ManualSale`: `seller` and `payer` required, no slot for an Offering or a Contract (closed class); that the payer is another Node is a comment in `ManualSale` |
| 18.15 | checked | `ManualSale.to_wallet` (required); that it is the seller's default Wallet is a comment in `ManualSale` |
| 18.16 | checked | `ManualSale.seller`; a manual sale names no Offering |
| 18.17 | checked | `ManualSale.seller` has range `InternalNode` |
| 18.18 | checked | `ManualSale.cost_reading`, with no default; that an internal payer records it is a comment in `ManualSale` |
| 18.19 | checked | class `DirectTransfer` (`from_node` and `to_node` required) |
| 18.20 | rendered, not checked | comment in `DirectTransfer`: a reading rule |
| 18.21 | checked | class `Loan`, is_a `DirectTransfer`: `from_node` is the lender, `to_node` the borrower |
| 18.22 | checked | rule in `Loan`: a loan names no `repays` and no `pays_interest_of`; that a released disbursement or a payout is never a loan is a comment in `DirectTransfer` |
| 18.23 | checked | `Loan.repayment_date` (optional) |
| 18.24 | checked | `Loan.interest` (optional, at least 0) |
| 18.25 | checked | `DirectTransfer.repays`; that it goes from the borrower to the lender is a comment in `DirectTransfer` |
| 18.26 | checked | `DirectTransfer.pays_interest_of`; that it goes from the borrower to the lender is a comment in `DirectTransfer` |

## Section 19 · Payments, equity and results, Reading a P&L

| Statement | Status | Where |
|---|---|---|
| 19.1 | checked | class `PAndL` (abstract); `Payment.made_on` and `DirectCost.recorded_on` (required) place every recorded value in a period |
| 19.2 | checked | `PAndL` is abstract and no class records revenue, cost totals or margins |
| 19.3 | rendered, not checked | comment in `PAndL`: a reading rule |
| 19.4 | rendered, not checked | comment in `PAndL`: a formula |
| 19.5 | rendered, not checked | comment in `PAndL`: a reading rule |
| 19.6 | rendered, not checked | comment in `PAndL`: a reading rule |
| 19.7 | rendered, not checked | comment in `PAndL`: a formula |
| 19.8 | checked | `RoutedAmount.origin_offering`; that it is present unless the amount comes from a manual sale is a comment in `RoutedAmount` |
| 19.9 | checked | class `RoutedAmount`: routed amounts are recorded values |
| 19.10 | rendered, not checked | comment in `PAndL`: the division; the method is `InternalNode.allocation_method` |
| 19.11 | checked | enum `AllocationMethod`, a closed list of four values |
| 19.12 | checked | `InternalNode.allocation_method`, `ifabsent` Proportional to revenue |
| 19.13 | rendered, not checked | comment in `PAndL`: a sum |
| 19.14 | rendered, not checked | comment in `PAndL`: a reading rule |
| 19.15 | rendered, not checked | comment in `PAndL`: a formula |
| 19.16 | rendered, not checked | comment in `PAndL`: a formula |
| 19.17 | rendered, not checked | comment in `PAndL`: a formula; the headcount is `Offering.allocation_headcount` |
| 19.18 | checked | `Offering.allocation_headcount`, apart from the employee headcount of a Node (`Node.employee_headcount`) |
| 19.19 | rendered, not checked | comment in `PAndL`: a formula and a sum; the weight is `Offering.allocation_weight` (0 to 10,000) |
| 19.20 | rendered, not checked | comment in `PAndL`: a formula |
| 19.21 | rendered, not checked | comment in `PAndL`: a formula |
| 19.22 | rendered, not checked | comment in `PAndL`: a formula |
| 19.23 | rendered, not checked | comment in `PAndL`: a formula |
| 19.24 | rendered, not checked | comment in `PAndL`: a formula |
| 19.25 | rendered, not checked | comment in `PAndL`: a formula |
| 19.26 | rendered, not checked | comment in `PAndL`: a formula |
| 19.27 | rendered, not checked | comment in `PAndL`: a formula |
| 19.28 | rendered, not checked | comment in `PAndL`: a formula |
| 19.29 | checked | class `PAndLObjective`: `unit_type` and `stage` required |
| 19.30 | rendered, not checked | comment in `PAndLObjective`: at most one per pair ties different objects |
| 19.31 | checked | `PAndLObjective.margin` (enum `Margin`, required) and `PAndLObjective.percentage` (required) |
| 19.32 | checked | `PAndLObjective.percentage` has no bounds: zero, negative or positive |
| 19.33 | checked | `PAndLObjective.percentage` has no default |
| 19.34 | rendered, not checked | comment in `PAndLObjective`: a rule about the calculation |

## Section 20 · Payments, equity and results, Equity

| Statement | Status | Where |
|---|---|---|
| 20.1 | checked | class `CapTable`, `CapTable.node` (required, range `InternalNode`) |
| 20.2 | rendered, not checked | comment in `CapTable`: one Cap Table per internal Node ties different objects; `CapTable.node` identifies the Node |
| 20.3 | checked | `CapTableLine`: exactly one of `holder_node` and `holder_person`; class `PersonHolder` |
| 20.4 | checked | `CapTableLine.basis_points` (0 to 10,000) |
| 20.5 | rendered, not checked | comment in `CapTable`: a sum |
| 20.6 | rendered, not checked | comment in `CapTable`: needs the history of the Cap Table |
| 20.7 | rendered, not checked | comment in `CapTable`: the state at creation is history; a first allocation that states otherwise is `CapTable.first_allocation` |
| 20.8 | checked | `CapTable.first_allocation` (optional), with any holders |
| 20.9 | rendered, not checked | comment in `CapTable`: the state at creation is history |
| 20.10 | rendered, not checked | comment in `CapTable`: the model holds no history of equity changes |
| 20.11 | rendered, not checked | comment in `CapTable`: equity changes are not recorded |
| 20.12 | rendered, not checked | comment in `CapTable`: history, and ties a Cap Table to the Investments on its Node |
| 20.13 | rendered, not checked | comment in `CapTable`: an event, and ties holders to the parties of an Investment |
| 20.14 | rendered, not checked | comment in `CapTable`: history |
| 20.15 | rendered, not checked | comment in `CapTable`: ties Investments together |
| 20.16 | rendered, not checked | comment in `CapTable`: history |
