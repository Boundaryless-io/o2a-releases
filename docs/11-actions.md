# Actions

This page is a **reading aid**. The Fundamentals present O2A by concept; here the same statements are arranged by what can be done. For each act, such as creating a Node, publishing a version of a Billable Interface, signing an Investment or reading a P&L, the page lists the statements that govern it, quoted word for word.

The acts are grouped by the object they concern, in the order of the Fundamentals, from Configuration Artifact and Node to Contract, Wallet, P&L and Cap Table. Their labels are plain English and are not O2A terms: **only the statements define O2A**. One statement can appear under several acts, because one rule can govern more than one of them.

The index says what an act requires and what it changes, and, where a statement says so, who may perform it. Use it to check an act against the text, then read each statement in its place in the Fundamentals.

## Configuration Artifact

### Write a configuration in Draft

- **2.1** Configuration is the process by which an organization tailors O2A to its structure.
- **3.10** In Draft, configuration rules and structure are being defined.
- **3.11** A Draft artifact exists as authored configuration but does not unlock dependent areas.
- **3.14** A Configuration Artifact is unlocked only when every artifact it depends on is Validated or Iterated.
- **3.23** Explicit authoring of CA-UNILIF is optional.
- **3.26** An explicit CA-UNILIF Draft is not an omitted artifact.

### Validate or iterate configuration

- **3.9** The configuration governance state set is exactly Draft, Validated and Iterated.
- **3.12** A Validated artifact has been confirmed and actively governs behavior.
- **3.13** An Iterated artifact has been refined at least once after validation and governs behavior as a Validated artifact does.
- **3.14** A Configuration Artifact is unlocked only when every artifact it depends on is Validated or Iterated.
- **3.15** CA-CUSNED and CA-UNITYP depend on no other artifact.
- **3.16** CA-OFFTAX depends on CA-CUSNED and CA-UNITYP.
- **3.17** CA-UNILIF depends on CA-UNITYP.
- **3.18** CA-PLMGMT depends on the effective CA-UNILIF basis, explicit or implicit.
- **3.19** CA-SHRSVC depends on CA-PLMGMT.
- **3.20** CA-GTMACC depends on CA-CUSNED, CA-UNITYP and the effective CA-UNILIF basis.
- **3.24** An omitted CA-UNILIF uses one supplied implicit stage after the Validated Unit Type prerequisite.
- **3.25** That permitted implicit basis counts as the effective Validated CA-UNILIF state for unlocking CA-PLMGMT and CA-GTMACC.
- **3.34** CA-CUSNED, CA-UNITYP, CA-OFFTAX and CA-PLMGMT form the minimally required configuration basis.
- **3.35** An organization is operational only when each artifact of its minimally required configuration basis is Validated or Iterated.
- **3.38** CA-GTMACC is required where access to external buyers needs governance.

## Customer type and Need

### Define Customer types and Needs

- **3.29** A Customer type is a customer segment configured in CA-CUSNED.
- **3.31** A Need may identify the Customer type that has it.
- **3.32** Customer types and Needs are authored in CA-CUSNED and referenced from the Offering graph.
- **6.8** A Customer type cannot be removed from the configuration while an external Node names it.

### Read Need coverage

- **11.56** Coverage is a derived reading of Addresses Relations and Need categories in CA-CUSNED.
- **11.57** Coverage requires the governing Need categories, historical Addresses Relations and the reading time t.
- **11.58** Coverage is binary for each Need: at least one addressing Offering at t, or none.
- **11.59** A coverage result lists every current organization Need, including all uncovered Needs.
- **11.60** A Retired Offering with a valid Addresses Relation still covers its Need, and the result shows Retired.
- **11.61** An external Offering does not count in Need coverage.

## Node

### Create a Node

- **3.36** Nodes, Offerings and Contracts can be created only after their governing configuration basis exists.
- **4.7** Every organization has one Root.
- **4.12** An ordinary internal non-root Node without an explicit parent is a direct child of Root.
- **5.2** Each internal Node belongs to exactly one Unit Type.
- **5.3** Every internal Node references exactly one Unit Type in CA-UNITYP.
- **5.8** Creation and parent reassignment require the parent’s Unit Type to permit children.
- **5.9** Creation and parent reassignment require the child’s Unit Type to permit a parent.
- **5.10** These hierarchy permissions also apply to an implicit Root parent.
- **5.21** A Container Node can contain child Nodes in the operating hierarchy; it does not require a child at creation.
- **7.1** Root is created once, when the organization is set up.
- **7.2** Root receives its Unit Type when the organization is set up.
- **17.4** Every internal Node has exactly one default Wallet; every Offering except an external Offering has exactly one matching Offering Wallet.
- **20.2** Every internal Node has exactly one Cap Table from creation; an external Node has no Cap Table of its own. Each Cap Table identifies the Node whose equity it records.
- **20.7** A new internal Node other than Root or a contract node holds all of its own equity, unless its first allocation states otherwise.
- **20.8** That first allocation can give the equity to the Parent of the Node or to Root, or divide it among several holders.
- **20.9** At its creation, Root holds all of its own equity.

### Record an external Node

- **4.13** An external Node represents a party outside the Root organization and stays outside its operating hierarchy.
- **4.14** An external Node has no parent.
- **4.15** An external Node has no child.
- **4.16** Root is never external.
- **5.4** An external Node has no Unit Type.
- **17.7** O2A tracks no Wallet for an external Node.
- **20.2** Every internal Node has exactly one Cap Table from creation; an external Node has no Cap Table of its own. Each Cap Table identifies the Node whose equity it records.

### Create a Node through a Joint Venture

- **14.12** Only the Joint Venture variant of Revenue Split creates a Node at Contract signature; this Node is called a contract node.
- **15.2** An external Node cannot be a contract node.
- **15.3** No existing Node or Contract is later turned into a contract node.
- **15.4** Being a contract node is permanent.
- **15.8** In one act, a Joint Venture creates its contract node, the default Wallet and the first Cap Table of that Node, and sets its revenue allocation.
- **15.9** A Joint Venture names the Unit Type of its contract node.
- **15.10** A Joint Venture may name the Parent of its contract node; without one, the contract node is a direct child of Root.
- **15.11** At creation a contract node has only its default Wallet, which is the source collection point of its Joint Venture. A Joint Venture that is an integral split also covers the Offering Wallets that its contract node gains later.
- **15.13** Every constructor of a Joint Venture is one of its parties.
- **15.14** A Joint Venture carries two allocations among its constructors: a Cap Table allocation for its contract node and a revenue allocation.
- **15.16** The first Cap Table of a contract node is the Cap Table allocation of its Joint Venture. Every holder of that first Cap Table is a constructor.
- **15.17** A contract node never starts by owning itself.

### Move a Node

- **4.9** Root always occupies the top of the operating hierarchy.
- **4.10** The internal operating hierarchy is a rooted, acyclic tree of arbitrary depth.
- **4.11** The organization root remains parentless.
- **4.12** An ordinary internal non-root Node without an explicit parent is a direct child of Root.
- **4.13** An external Node represents a party outside the Root organization and stays outside its operating hierarchy.
- **4.14** An external Node has no parent.
- **4.15** An external Node has no child.
- **5.8** Creation and parent reassignment require the parent’s Unit Type to permit children.
- **5.9** Creation and parent reassignment require the child’s Unit Type to permit a parent.
- **5.10** These hierarchy permissions also apply to an implicit Root parent.
- **7.7** Parent reassignment changes only the operating hierarchy.
- **7.8** Parent reassignment preserves equity.

### Set the stage of a Node

- **7.4** An internal Node has exactly one current Node Lifecycle Stage.
- **7.5** Each supplied Node Lifecycle Stage must belong to that Node's Unit Type.
- **7.6** Stage strings establish no global taxonomy, stage order or transition graph.

### Name the Customer type of an external Node

- **6.4** An external Node can name one Customer type from the organization's configuration. The Customer type says which customer segment the external Node belongs to.
- **6.5** An external Node that buys through a Purchase must name its Customer type.
- **6.6** An external Node that only invests, holds equity, is a Revenue Split destination, sells external Offerings, lends or borrows needs no Customer type.
- **6.7** A Customer type classifies an external Node and neither adds nor removes any of its roles.
- **6.8** A Customer type cannot be removed from the configuration while an external Node names it.

### Terminate a Node

- **7.3** Root never terminates.
- **15.7** A contract node terminates only together with its Joint Venture, in the same act.

### Record the employee headcount of a Node

- **4.4** A Node can record its employee headcount.

## Unit Type

### Define a Unit Type

- **5.1** A Unit Type is a category of Nodes defined by an organization, with common rules for Nodes of that type.
- **5.6** Each Unit Type explicitly states whether its Nodes may contain children.
- **5.7** Each Unit Type explicitly states whether its Nodes may have a parent.
- **5.12** Each Unit Type selects exactly one Node archetype.
- **5.13** Each internal Node has the Node archetype selected for its Unit Type.
- **5.14** Different Unit Types can select the same Node archetype.
- **5.15** The allowed node archetypes are Core, Supporting, Generic, Container and Unspecified.
- **5.19** The Unspecified Node archetype is the explicit fallback when the Node archetype is not yet determined.
- **5.20** Core, Supporting, Generic and Unspecified describe Unit Types for analysis; none of them limits what the Nodes of a Unit Type may do.
- **5.23** Container is the only Node archetype that limits what its Nodes may do: it limits the ownership of Offerings.
- **10.3** Each Unit Type explicitly states whether its Nodes may provide shared services.

## Offering

### Create an Offering

- **3.36** Nodes, Offerings and Contracts can be created only after their governing configuration basis exists.
- **5.24** A Container Node cannot own an Offering.
- **8.5** An Offering that is neither a Bundle nor an external Offering belongs to one eligible internal Node.
- **8.8** External Nodes own no ordinary Offerings.
- **8.12** Every ordinary Offering has one Offering Taxonomy Type and one selected business equation.
- **9.56** An ordinary Offering starts with its Offering Taxonomy Type's default equation.
- **10.24** An Offering is created in Draft.
- **15.12** After its creation, a contract node can own Offerings when its Unit Type permits it.
- **17.4** Every internal Node has exactly one default Wallet; every Offering except an external Offering has exactly one matching Offering Wallet.
- **17.5** An Offering Wallet belongs to the owner of its Offering.

### Change the business equation

- **8.15** An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional.
- **8.17** Without an Offering Archetype, all fourteen business equations are admissible.
- **9.14** A change of equation, Offering Unit, terms, billing period or SLA requires a new version.
- **9.57** An ordinary Offering can change its equation only within the permitted set; each change records the date, previous equation, new equation, reason and actor.

### Change the state of an Offering

- **10.23** Offering states are Draft, Active, Deprecated and Retired.
- **10.25** Only a Draft Offering can become Active.
- **10.26** An ordinary Offering can become Active only if it is still valid against its Offering Taxonomy Type, the Unit Type of its owner and its business equation.
- **10.27** An Offering other than a shared-service Offering can become Active only with a published Billable Interface version.
- **10.28** Only Active Offerings accept new Purchases, including Bundles.
- **10.29** Deprecation or retirement preserves existing Billable Interface versions and existing Contracts.
- **11.16** An Offering cannot become Active while one of its required prerequisites is not Active.
- **11.46** A Bundle that is not Retired becomes Deprecated when one of its components becomes Deprecated or Retired.
- **11.60** A Retired Offering with a valid Addresses Relation still covers its Need, and the result shows Retired.

### Calculate the composed cost of an Offering

- **11.9** An Instance Of Relation points from an Offering to the platform Offering of which it is one instance. Its multiplicity states among how many instances the cost of the platform is divided.
- **11.47** Composed cost is calculated from the applicable Relations, published component Billable Interfaces and supplied inputs.
- **11.48** Composed cost counts three kinds of component of an Offering: an Offering it depends on in the encapsulated sense, an Offering that composes into it, and the platform of which it is an instance.
- **11.49** Each component contributes the amount that its own published Billable Interface gives for the period with the inputs supplied for it; a platform contributes that amount divided by the multiplicity.
- **11.50** Composed cost adds the direct components only: the published price of a component already includes its own dependencies.
- **11.51** A Depends On Relation in the prerequisite sense, an Aggregates Relation and every Relation outside the structural plane never enter composed cost.
- **11.52** An internal Offering can depend on an external Offering. When that dependency is encapsulated, the published price of the external Offering enters composed cost.
- **11.53** Composed cost reads published default terms.

### Mark an Offering for sale outside the organization

- **3.8** Go-to-Market Access (CA-GTMACC) governs which Unit Types may offer to external Nodes and at which Node Lifecycle Stages.
- **3.38** CA-GTMACC is required where access to external buyers needs governance.
- **8.9** An Offering can carry a mark that it is intended for sale outside the organization.
- **8.10** The mark does not make the Offering an external Offering or its owner an external Node.

## Offering Taxonomy Type

### Define an Offering Taxonomy Type

- **8.13** An Offering Taxonomy Type lists the Unit Types whose Nodes can sell Offerings of that type. Root's Unit Type need not be listed.
- **8.16** An Offering Taxonomy Type may name one standard Offering Archetype.
- **9.55** An Offering Taxonomy Type chooses one default business equation within its admissible set.
- **11.22** An Offering Taxonomy Type can declare the connections its Offerings admit. Each declaration names a Relation type; it may also name the Offering Taxonomy Type at the other end, the sense of a Depends On Relation and whether the connection is required.
- **11.24** The declarations are defaults and constraints for a kind of Offering; the Relations of each Offering state the facts.
- **11.35** The bundle Offering Archetype creates no Bundle behavior. Bundle behavior comes only from composition.

### Change the default equation of an Offering Taxonomy Type

- **9.58** An Offering Taxonomy Type default change does not rewrite existing Offerings or existing Contracts.

## Billable Interface

### Publish a version

- **9.5** A billing period is a month, quarter, half-year or year.
- **9.8** A service level agreement (SLA) specifies service metrics, their levels and their measurement sources within a Billable Interface version.
- **9.11** A published Billable Interface of an ordinary Offering requires at least one SLA metric.
- **9.12** A Billable Interface version publishes its equation, terms, billing period, validity and SLA.
- **9.13** A published Billable Interface version is immutable.
- **9.14** A change of equation, Offering Unit, terms, billing period or SLA requires a new version.
- **9.15** At most one Billable Interface version is effective for new Contracts at a time.
- **9.16** A second simultaneous pricing option requires a separate Offering.
- **9.51** Unit based, Tiered usage, Volume usage, Two part tariff, Per seat, Time and materials and Transaction fee require an explicit Offering Unit.
- **9.52** Fixed price per scope names its scopes; Outcome based defines its outcome; Parametric subscription names its parameters.

### Calculate the amount of a billing period

- **9.6** A Billable Interface maps its configured terms and one billing period's inputs to an amount.
- **9.20** Unit based multiplies the unit rate by the number of units.
- **9.21** Tiered usage applies each pricing band's rate to the units within that band, then applies the excess rate above the last band.
- **9.22** Volume usage selects the rate for the highest threshold reached by the total quantity and applies that rate to all units.
- **9.24** Flat subscription charges a fixed fee for a billing period, reduced in proportion to the active days for a partial period.
- **9.25** Per seat multiplies the seat rate by the seat count. The terms select the peak, average or end-of-period count.
- **9.26** Plan charges the fee of each selected plan in proportion to the days spent on that plan during the billing period.
- **9.27** Parametric subscription adds a base amount to the sum of named parameter values multiplied by their coefficients. Only the base uses the covered-day proportion.
- **9.29** Two part tariff adds a fixed fee to a unit rate multiplied by usage. Only the fixed fee uses the covered-day proportion.
- **9.31** A markup is a percentage of the cost it applies to: the marked-up cost is that cost plus that percentage of it.
- **9.32** Cost pass through charges the provider cost plus the agreed markup.
- **9.34** Time and materials adds the amount for hours at each role's agreed rate to material costs with the agreed markup.
- **9.35** Fixed price per scope multiplies each named scope price by the number of accepted scopes and adds the results.
- **9.36** Outcome based multiplies the price per defined outcome by the number of achieved outcomes.
- **9.37** For Outcome based, Measurements of the defined outcome are the evidence of the number of achieved outcomes.
- **13.10** For Fixed price per scope, an accepted scope is a Reached Milestone of the Purchase; that Milestone names the scope.
- **13.11** The acceptance of a scope moves no money by itself; it adds to the accepted scopes that the billing period counts.

### Calculate the take of an intermediary

- **9.40** Each referenced transaction names its buyer, the buyer's Purchase of the intermediary Offering, the seller Offering and the amount of the transaction.
- **9.41** A referenced transaction requires an Aggregates Relation from the seller Offering to the intermediary Offering that holds when the transaction occurs.
- **9.42** For Transaction fee and Percentage take, a referenced transaction is counted only once and belongs to the buyer's Purchase.
- **9.43** Transaction fee multiplies the fee per transaction by the number of referenced transactions.
- **9.44** Percentage take applies an agreed percentage to the sum of referenced transaction amounts.
- **9.45** For Percentage take, the terms specify whether the take is added to the buyer amount or deducted from seller receipts.
- **9.46** For Percentage take, a take added to the buyer amount means the buyer pays the seller amounts plus the take; a take deducted from seller receipts reduces what the sellers receive.
- **9.47** For Transaction fee and Percentage take, only the take is revenue of the intermediary.
- **9.49** A supplier invoice in bulk, without transaction data for each buyer, is a resale and computes no take: the reseller records the supplier cost and the sale of its own Offering.
- **11.10** An Aggregates Relation points from a seller Offering to the Offering of an intermediary.
- **11.11** The Node that owns the Offering at the target end of an Aggregates Relation is an intermediary.

### Record a Measurement

- **9.9** Oracle denotes an external information source, distinct from a person’s human attestation, and is the named evidence source for current SLA and outcome Measurements.
- **9.10** A Measurement is a recorded value from an Oracle.
- **9.37** For Outcome based, Measurements of the defined outcome are the evidence of the number of achieved outcomes.

## Shared-service Offering

### Provide a shared service

- **3.37** CA-SHRSVC is required to create shared-service Offerings.
- **10.1** A shared-service Offering is an Offering through which a Node provides a service shared within the organization.
- **10.4** A Shared Service Provider's Unit Type must permit shared-service provision.
- **10.5** An external Node provides no shared services.

### Select the payment model of a shared service

- **10.9** Each shared-service Offering explicitly selects one payment model: Percentage of Revenue, Fixed per Employee or Fixed Allocation.
- **10.14** The selected payment model uses its matching parameter; the other payment parameters do not apply.
- **10.15** CA-SHRSVC supplies optional parameter defaults; it never selects a payment model implicitly.
- **10.16** An explicit Offering parameter takes precedence over its matching CA-SHRSVC default; an omitted parameter requires that default or an explicit value.

### Charge and pay a shared service

- **10.10** Percentage of Revenue applies the Offering's selected percentage to the consuming Node's revenue.
- **10.11** Fixed per Employee multiplies the Offering's amount per employee by the consuming Node's employee headcount.
- **10.12** Fixed Allocation charges the Offering's fixed amount.
- **10.13** Each shared-service Offering states the period that its charge covers.
- **10.17** Each consuming Node has a configured payer, independent of the payment model: the same Node, its Parent or Root.
- **10.18** An external Node pays no shared services.
- **10.19** The consuming Node still supplies the revenue or headcount basis when its Parent or Root pays.
- **10.20** A shared-service charge preserves the identity of its consuming Node.
- **10.21** A shared-service charge is revenue on its Offering and Fixed Cost of its payer.
- **14.16** A shared-service charge carries the tags of its Offering.

## External Offering

### Record an external Offering and its terms

- **6.2** An external Node can own external Offerings.
- **8.6** An external Offering is something an external Node provides to the organization. It belongs to that external Node.
- **10.30** The organization records the terms of an external Offering as its external Node offers them.
- **10.31** An external Offering publishes its price on Billable Interface versions, like an ordinary Offering. An SLA is optional.
- **10.32** An external Offering names one Offering Archetype and uses one business equation that the archetype permits.
- **10.33** An external Offering has no Offering Taxonomy Type.

## Relation

### End a Relation

- **11.41** A Relation holds from its start date, inclusive, until its end date, exclusive. Without an end date, it holds from its start date onward.
- **11.42** Retirement preserves a Relation as readable history rather than deleting it.
- **11.44** A component leaves a Bundle when its Composes Into Relation to the Bundle ends. From that day the Bundle's Revenue Split stops routing to that component.

### Declare that an Offering depends on another

- **11.7** A Depends On Relation points from an Offering to an Offering it depends on.
- **11.12** A Depends On Relation has one of two senses: encapsulated or prerequisite.
- **11.13** An encapsulated dependency is invisible to the buyer and priced inside the dependent Offering: the price of the Offering it depends on is a cost of the dependent Offering.
- **11.14** In a prerequisite dependency, the buyer must already have the Offering depended on: the buyer buys both Offerings, each from its own seller, and the prices add up.
- **11.15** A prerequisite can be marked required. The mark affects only the activation of the dependent Offering.
- **11.24** The declarations are defaults and constraints for a kind of Offering; the Relations of each Offering state the facts.
- **11.52** An internal Offering can depend on an external Offering. When that dependency is encapsulated, the published price of the external Offering enters composed cost.

### Declare that an Offering addresses a Need

- **8.3** An Offering can provide value to customers by addressing a Need.
- **8.4** An Offering may address no Need.
- **11.3** A Relation connects an Offering to an Offering in a specified direction and with a specified type, except Addresses, which connects an Offering to a Need category.
- **11.21** Addresses belongs to the demand plane. It is the only link between an Offering and a Need.

### Connect two Offerings

- **11.4** O2A defines exactly eight Relation types: Depends On, Composes Into, Instance Of, Aggregates, Substitutable, Complements, Replaces and Addresses.
- **11.5** A plane groups Relation types by purpose. Each Relation type belongs to one of five planes: structural, alternative, commercial, lifecycle or demand. The type determines the plane.
- **11.6** Depends On, Composes Into, Instance Of and Aggregates belong to the structural plane.
- **11.17** Only a Depends On Relation has a sense, and only an Instance Of Relation has a multiplicity.
- **11.18** Substitutable belongs to the alternative plane and is symmetric; it serves the de-duplication of Offerings.
- **11.19** Complements belongs to the commercial plane: it points from an Offering to another Offering that it makes more useful when a buyer has both. By itself it creates no Bundle.
- **11.43** Structural Relations that hold at the same time must form no cycle.

### Declare that an Offering replaces another

- **11.20** Replaces belongs to the lifecycle plane: it records that one Offering is the successor of another. By itself it changes the state of no Offering.

## Bundle

### Create a Bundle

- **10.24** An Offering is created in Draft.
- **11.8** A Composes Into Relation points from a component Offering to the Bundle it belongs to.
- **11.26** A Bundle is a flat composition of at least two Offerings sold together as one unit.
- **11.27** A Bundle can be a component of another Bundle.
- **11.29** A Bundle belongs to the organization.
- **11.32** An external Offering cannot be a component of a Bundle.
- **11.35** The bundle Offering Archetype creates no Bundle behavior. Bundle behavior comes only from composition.
- **11.36** The Offering Taxonomy Type of a Bundle need not name the bundle Offering Archetype.
- **14.10** Bundle Linked Revenue Split is created with its Bundle; its source is the organization-owned Bundle Wallet and its destinations are component Offering Wallets.
- **17.6** A Bundle Wallet is the Offering Wallet of a Bundle.

### Sell a Bundle

- **11.30** Root sells a Bundle on the organization’s behalf.
- **11.31** Root may sell an organization-owned Bundle for the organization even when Root is a Container.
- **11.37** A Bundle sells its components together at one price and collects the revenue.
- **11.38** Every component of a Bundle is required and the components activate together, so the buyer buys all of them or none.
- **13.4** The Purchase seller must own the sold Offering, except when Root sells a Bundle.

### Divide the revenue of a Bundle

- **11.39** The revenue of a Bundle is divided among its components on the gross amount, through the Bundle’s Revenue Split.
- **11.40** The part of a Bundle's revenue that its Revenue Split leaves unallocated is revenue of Root, read on the Bundle's own line in Root's P&L.
- **11.44** A component leaves a Bundle when its Composes Into Relation to the Bundle ends. From that day the Bundle's Revenue Split stops routing to that component.
- **11.45** The share of a component that has left stays in the Bundle Wallet as revenue of Root until the allocation changes. The other components keep their shares.
- **14.10** Bundle Linked Revenue Split is created with its Bundle; its source is the organization-owned Bundle Wallet and its destinations are component Offering Wallets.

### Publish the pricing and SLA of a Bundle

- **11.28** A Bundle has one Offering Taxonomy Type and one business equation and publishes its own pricing and SLA on its Billable Interface.

### Change the state of a Bundle

- **10.28** Only Active Offerings accept new Purchases, including Bundles.
- **11.25** A Bundle is an Offering and inherits the general Offering model.
- **11.46** A Bundle that is not Retired becomes Deprecated when one of its components becomes Deprecated or Retired.
- **14.11** The validity of a Bundle Linked Revenue Split follows its Bundle lifecycle and has no independent temporal validity.

See also: [Change the state of an Offering](#change-the-state-of-an-offering).

## Contract

### Create a Contract

- **3.36** Nodes, Offerings and Contracts can be created only after their governing configuration basis exists.
- **5.26** A Container Node may act as buyer, investor, investee, Revenue Split participant or equity holder when the other Contract rules permit.
- **6.1** An external Node may act as a Contract party, Purchase buyer, seller of its external Offerings, investor, holder of another Node’s equity, Revenue Split destination, lender or borrower.
- **12.4** A Contract party may be an external Node.
- **12.5** Contract parties identify at least two distinct Nodes; two roles held by one Node do not satisfy that requirement.

### Sign a Revenue Split or an Investment

- **12.8** Signed means that all the parties have agreed and the Contract is not yet Active.
- **12.10** An incomplete Draft does not establish that signing or activation is permitted.
- **12.12** A Purchase is never Signed: its agreement and its activation are one moment.
- **12.13** A Revenue Split follows Draft → Signed → Active → Terminated.
- **12.14** An Investment follows Draft → Signed → Active → Terminated.
- **12.15** Apart from the contract node of a Joint Venture and the Cap Table allocation of an Investment, the effects of a Revenue Split or an Investment start at activation: routing, disbursements and Milestone effects.

See also: [Sign an Investment](#sign-an-investment).

### Cancel a signed Revenue Split or Investment

- **12.16** A Contract cannot skip a state, except for the cancellation of a Signed Revenue Split or Investment.
- **12.17** A Signed Revenue Split or Investment can be cancelled before it becomes Active: it goes from Signed to Terminated.
- **12.18** A cancellation before activation records when and why it happened, and that the Contract never became Active.
- **16.9** Cancelling a Signed Investment does not reverse the Cap Table allocation it set.

### Activate a Contract

- **12.7** Draft means the terms are being prepared and the Contract has no effect.
- **12.9** Active permits the concrete Contract’s applicable effects; Terminated records completion or cancellation.
- **12.10** An incomplete Draft does not establish that signing or activation is permitted.
- **12.16** A Contract cannot skip a state, except for the cancellation of a Signed Revenue Split or Investment.

See also: [Activate a Purchase](#activate-a-purchase), [Activate a Revenue Split](#activate-a-revenue-split), [Activate an Investment](#activate-an-investment).

### Terminate a Contract

- **12.9** Active permits the concrete Contract’s applicable effects; Terminated records completion or cancellation.
- **12.16** A Contract cannot skip a state, except for the cancellation of a Signed Revenue Split or Investment.
- **15.6** When a Joint Venture terminates, its contract node terminates in the same act.

### Pay a contribution through a Purchase or a Revenue Split

- **15.24** A contribution is paid through a Purchase or a Revenue Split, never both for the same contribution.
- **15.25** The contract node of a Joint Venture can buy contributions from other Nodes through Purchases.
- **15.26** When a Joint Venture is not an integral split, its contract node can also pay contributors through a Standalone Revenue Split on the Offering Wallet of an Offering it sells, and keep the rest.
- **18.13** A contribution of an external party is paid once: by a cost recorded directly, through a Purchase or through a Revenue Split.

## Milestone

### Accept a Milestone

- **12.20** A Milestone describes the condition that guarantees its acceptance.
- **12.22** Milestone states are Pending and Reached; the only transition is Pending → Reached.
- **12.23** Pending means the Milestone has not been accepted; Reached means it has been accepted.
- **12.24** Accepting a Milestone records the time of acceptance and does not change the state of its Contract.
- **13.10** For Fixed price per scope, an accepted scope is a Reached Milestone of the Purchase; that Milestone names the scope.
- **13.11** The acceptance of a scope moves no money by itself; it adds to the accepted scopes that the billing period counts.
- **16.8** The resulting Cap Table allocation of an Investment is not a Milestone effect.
- **16.16** A disbursement is released once, on a fixed date or by acceptance of a Milestone of its Investment.
- **16.17** Acceptance of a Milestone releases once each disbursement tied to it: a lump sum is paid and a stream starts. A Milestone releases only what its Investment schedules.
- **16.20** A Milestone can carry effects, which take place when it is accepted. O2A defines three effects: Move Cash, Change Parameters and Move Equity.
- **16.21** A Milestone of an Investment can release a scheduled lump sum (Move Cash), start a scheduled bounded recurring stream (Change Parameters) or move equity (Move Equity).
- **16.22** Revenue Split Milestones may change future allocation parameters only; they never change Joint Venture equity or rewrite prior routing.
- **16.23** A Milestone of a Purchase carries no effect.
- **16.24** Milestone effects take place only while the Contract is Active.
- **20.13** A Milestone that moves equity moves it from holder to holder among the existing holders, the investors and the investee of its Investment.

## Purchase

### Activate a Purchase

- **6.5** An external Node that buys through a Purchase must name its Customer type.
- **10.28** Only Active Offerings accept new Purchases, including Bundles.
- **11.14** In a prerequisite dependency, the buyer must already have the Offering depended on: the buyer buys both Offerings, each from its own seller, and the prices add up.
- **12.11** A Purchase follows Draft → Active → Terminated.
- **12.12** A Purchase is never Signed: its agreement and its activation are one moment.
- **13.1** A Purchase is a Contract through which one Node buys exactly one Offering from another Node.
- **13.6** A Purchase requires an Offering that is Active when the Purchase becomes Active.
- **13.7** A Purchase may agree its own values for Interface terms and SLA levels at activation.
- **13.9** A Purchase that uses Fixed price per scope has at least one Milestone when it becomes Active; each of its Milestones names one scope of its Interface terms.
- **13.12** A Purchase that uses another business equation has no Milestones.

See also: [Activate a Contract](#activate-a-contract).

### Sell through a Purchase

- **3.8** Go-to-Market Access (CA-GTMACC) governs which Unit Types may offer to external Nodes and at which Node Lifecycle Stages.
- **3.38** CA-GTMACC is required where access to external buyers needs governance.
- **5.25** A Container Node cannot sell through a Purchase role that requires ownership of the sold Offering.
- **6.3** An external Node can sell its external Offerings to internal Nodes through a Purchase.
- **8.13** An Offering Taxonomy Type lists the Unit Types whose Nodes can sell Offerings of that type. Root's Unit Type need not be listed.
- **13.3** A seller is the Node that sells through a Purchase or a manual sale.
- **13.4** The Purchase seller must own the sold Offering, except when Root sells a Bundle.
- **13.5** A Purchase never has two external Nodes as parties.
- **18.1** A payment under a Purchase of an ordinary Offering lands on that Offering's Offering Wallet.

### Buy Offerings as inputs and resell them

- **9.49** A supplier invoice in bulk, without transaction data for each buyer, is a resale and computes no take: the reseller records the supplier cost and the sale of its own Offering.
- **11.1** Buying Offerings as inputs and reselling at an authored price is the base O2A dynamic, not composition.
- **11.2** The base dynamic uses Purchase contracts, costs tagged as COGS and the reseller's own price.

### Terminate a Purchase

- **13.8** Purchase termination records its exclusive coverage end and retains final covered obligations; it does not erase or zero debt.

### Buy an external Offering from an external Node

- **6.3** An external Node can sell its external Offerings to internal Nodes through a Purchase.
- **13.5** A Purchase never has two external Nodes as parties.
- **17.7** O2A tracks no Wallet for an external Node.
- **18.8** A payment to an external Node leaves the tracked Wallets, and a payment from an external Node enters them.
- **18.9** An external Offering has no Wallet. A payment for it leaves a Wallet of the internal buyer.
- **18.10** A payment for an external Offering is a cost of the internal buyer. It is not revenue of the organization.
- **18.12** When a cost comes from an agreement with an external party, an internal Node can buy an external Offering through a Purchase. The cost then names its seller and its terms. A cost from an external party is recorded once: directly or through a Purchase.

### Classify the cost of a Purchase

- **17.14** A cost marked as CAPEX stays a Fixed Cost, Offering COGS or General COGS.
- **17.19** An internal Node can mark as CAPEX a cost it records directly or the cost it reads as the buyer of a Purchase.
- **18.3** A Purchase can state how its buyer reads the cost: as a Fixed Cost, as Offering COGS or as General COGS. Without a statement the cost is a Fixed Cost.
- **18.4** In a Purchase, a Fixed Cost reading may name one Offering of the buyer, an Offering COGS reading names exactly one and a General COGS reading names none.
- **18.5** The Offering that takes the cost belongs to the buyer and is distinct from the Offering sold.
- **18.6** Each payment under a Purchase records the cost reading that applies when it is made; a later change to the Purchase does not rewrite that reading.
- **18.7** Each payment under a Purchase records the CAPEX mark that applies when it is made; a later change to the Purchase does not rewrite it.

## Revenue Split

### Create a standalone Revenue Split

- **14.2** A Revenue Split routes inbound revenue from its source collection points to its destinations. Each destination is either an external Node or a collection point of an internal Node.
- **14.9** Standalone Revenue Split is created manually, may use default or Offering Wallet sources, may route to default or Offering Wallets or to external Nodes, and may be indefinite or time-bounded.
- **14.30** A Revenue Split covers one source collection point or, as an integral split, a whole Node.
- **14.31** An integral split covers every collection point of its source Node, present and future, under one allocation.
- **14.32** An integral split can be created only when no other Revenue Split claims a collection point of its source Node. While it exists, it claims all of them.
- **14.34** Only a Standalone or a Joint Venture Revenue Split can be integral.
- **15.26** When a Joint Venture is not an integral split, its contract node can also pay contributors through a Standalone Revenue Split on the Offering Wallet of an Offering it sells, and keep the rest.

### Activate a Revenue Split

- **12.13** A Revenue Split follows Draft → Signed → Active → Terminated.
- **12.15** Apart from the contract node of a Joint Venture and the Cap Table allocation of an Investment, the effects of a Revenue Split or an Investment start at activation: routing, disbursements and Milestone effects.

See also: [Activate a Contract](#activate-a-contract).

### Select the revenue a split applies to

- **14.14** An Offering can carry tags, and a Contract can carry tags.
- **14.15** A payment for an Offering carries the tags of the Offering and, when it is made under a Contract, the tags of that Contract.
- **14.16** A shared-service charge carries the tags of its Offering.
- **14.17** A manual sale carries its own tags.
- **14.18** A Revenue Split can select incoming revenue at its source collection point according to the presence of a tag or any other agreed rule systems.
- **14.19** Without a selection rule, the Revenue Split applies to all incoming revenue at its source collection point.
- **14.20** A Revenue Split never routes a Direct Transfer.
- **14.21** A tag filter selects a payment when at least one payment tag exactly matches a tag listed in the filter.
- **14.22** An untagged payment does not pass a tag filter; several matching tags still produce only one allocation.
- **14.23** A payment that the selection rule excludes remains whole at the source collection point.
- **14.24** For example, a Revenue Split that selects the tag Partner allocates a payment tagged Partner; an untagged payment stays whole at the source collection point.
- **14.25** An excluded payment has not been allocated; an unallocated residual is the amount left after allocating a selected payment.

### Allocate revenue to the destinations

- **14.2** A Revenue Split routes inbound revenue from its source collection points to its destinations. Each destination is either an external Node or a collection point of an internal Node.
- **14.4** A Revenue Split allocates revenue through Fixed Percentage shares.
- **14.5** An allocation conserves the source amount.
- **14.6** An unallocated residual remains at the source collection point.
- **14.7** A Revenue Split share routed to an external Node is a payment to an external Node.
- **14.26** Only one Revenue Split can claim a source collection point at a time.
- **14.27** A second Revenue Split cannot claim an excluded payment or an unallocated residual at that source collection point.
- **14.33** In an integral split, an unallocated residual remains at the collection point where the revenue arrived.
- **19.8** A routed amount keeps the reference to the Offering whose sale produced it; an amount routed from a manual sale names no Offering.
- **20.5** A Cap Table totals exactly 10,000 basis points, while Revenue Split destinations total at most 10,000.

### Pass revenue on to a further Revenue Split

- **14.28** Revenue that reaches a destination collection point can enter its own Revenue Split; the resulting route must contain no cycle.
- **14.29** A destination may replace incoming payment tags with one specified tag; otherwise it preserves them. A downstream Revenue Split examines the received tags.

### Change future allocation parameters

- **16.22** Revenue Split Milestones may change future allocation parameters only; they never change Joint Venture equity or rewrite prior routing.

### Route or retain the revenue of a Joint Venture

- **15.11** At creation a contract node has only its default Wallet, which is the source collection point of its Joint Venture. A Joint Venture that is an integral split also covers the Offering Wallets that its contract node gains later.
- **15.14** A Joint Venture carries two allocations among its constructors: a Cap Table allocation for its contract node and a revenue allocation.
- **15.19** A Joint Venture routes revenue only to its constructors. Revenue routed to an internal constructor lands on the default Wallet of that constructor, never on an Offering Wallet of that constructor.
- **15.20** A Joint Venture states whether it routes its revenue on arrival or retains it. Without a statement it routes on arrival.
- **15.21** A Joint Venture that retains its revenue routes nothing and still claims its source: the revenue stays in the Wallets of its contract node, and the revenue allocation only records the agreed shares.
- **15.23** A payout of retained revenue to a constructor is recorded as a Direct Transfer from the contract node to that constructor. O2A defines no payout formula and guarantees neither a payout nor its time.
- **18.22** A Direct Transfer that records an amount released by an Investment, a payout of retained revenue, the repayment of a loan or the payment of its interest is never a loan.

## Investment

### Create an Investment

- **6.1** An external Node may act as a Contract party, Purchase buyer, seller of its external Offerings, investor, holder of another Node’s equity, Revenue Split destination, lender or borrower.
- **16.1** An Investment is a Contract that sets an existing internal Node's Cap Table allocation and may schedule capital payments to that Node.
- **16.2** An Investment has one or more investor Nodes.
- **16.3** The investee must be an internal Node that exists before Contract creation.
- **16.4** An Investment references no Offering.
- **16.11** A disbursement is a capital payment that an Investment schedules from one or more of its investors to the investee: a lump sum or a bounded recurring stream.
- **16.12** A bounded recurring stream has a total amount, a number of periods and a period type: month, quarter, half-year or year.
- **16.13** With several investors, each disbursement states how its amount is divided among them, in basis points that total exactly 10,000.
- **16.15** An Investment may have zero disbursements.

### Sign an Investment

- **16.5** An Investment creates no Node.
- **16.6** An Investment sets an explicit resulting Cap Table allocation when it becomes Signed.
- **16.7** The allocation may redistribute existing equity.
- **20.16** A new Investment on an investee cannot be signed while another Investment is Active on it.

See also: [Sign a Revenue Split or an Investment](#sign-a-revenue-split-or-an-investment).

### Activate an Investment

- **12.14** An Investment follows Draft → Signed → Active → Terminated.
- **12.15** Apart from the contract node of a Joint Venture and the Cap Table allocation of an Investment, the effects of a Revenue Split or an Investment start at activation: routing, disbursements and Milestone effects.
- **20.12** While an Investment is Active on a Node, the equity of that Node changes only through that Investment and its Milestones.
- **20.15** At most one Investment is Active on an investee at a time.

See also: [Activate a Contract](#activate-a-contract).

### Release a disbursement

- **16.11** A disbursement is a capital payment that an Investment schedules from one or more of its investors to the investee: a lump sum or a bounded recurring stream.
- **16.12** A bounded recurring stream has a total amount, a number of periods and a period type: month, quarter, half-year or year.
- **16.13** With several investors, each disbursement states how its amount is divided among them, in basis points that total exactly 10,000.
- **16.14** The investee never pays a part of a disbursement.
- **16.16** A disbursement is released once, on a fixed date or by acceptance of a Milestone of its Investment.
- **16.17** Acceptance of a Milestone releases once each disbursement tied to it: a lump sum is paid and a stream starts. A Milestone releases only what its Investment schedules.
- **16.18** A released stream pays, in each of its periods, the total amount divided by the number of periods, and ends after its last period.
- **16.19** Each amount released is recorded as a Direct Transfer from each investor that pays it to the investee; the investor parts add up to that amount.
- **18.19** Direct Transfer classifies capital or another Node transfer without P&L effect, including Investment disbursements and Joint Venture payouts of retained revenue.
- **18.22** A Direct Transfer that records an amount released by an Investment, a payout of retained revenue, the repayment of a loan or the payment of its interest is never a loan.

### Terminate an Investment

- **16.10** An Investment that becomes Terminated does not roll back equity.

## Wallet

### Overdraw a Wallet

- **17.8** A Wallet may have a negative balance; overdraft does not imply credit, interest or a P&L cost.

## Payments and costs

### Record a payment

- **17.3** A payment is a recorded amount that leaves a Wallet, lands on a Wallet, or both.
- **18.1** A payment under a Purchase of an ordinary Offering lands on that Offering's Offering Wallet.
- **18.2** A payment under a Purchase is recorded once. An internal seller reads it as revenue and an internal buyer reads it as a cost.
- **18.8** A payment to an external Node leaves the tracked Wallets, and a payment from an external Node enters them.

### Record a cost

- **17.10** Offering COGS is a cost recorded for one Offering and counts in that Offering’s P&L.
- **17.11** General COGS is a cost of goods sold that a Node records without a target Offering. It goes into the Node’s general pool.
- **17.12** Fixed Cost records a real fixed cost of a Node. It can be attributed to one of that Node's own Offerings.
- **17.14** A cost marked as CAPEX stays a Fixed Cost, Offering COGS or General COGS.
- **17.15** A Node can record a cost directly, without a Purchase, such as payroll, rent, tooling or overhead.
- **17.16** A recorded cost stays with the Node that recorded it.
- **17.17** A Node passes a cost to another Node only through a sale, which the seller reads as revenue and an internal buyer reads as a cost.
- **17.19** An internal Node can mark as CAPEX a cost it records directly or the cost it reads as the buyer of a Purchase.
- **17.20** A CAPEX mark can state the number of years over which the marked cost is depreciated.
- **17.21** O2A defines no way to depreciate a cost marked as CAPEX; an implementation can set one.
- **17.22** When an implementation depreciates a cost marked as CAPEX, a P&L reads only the parts that fall in its period, and the parts add up to the whole cost.
- **18.6** Each payment under a Purchase records the cost reading that applies when it is made; a later change to the Purchase does not rewrite that reading.
- **18.7** Each payment under a Purchase records the CAPEX mark that applies when it is made; a later change to the Purchase does not rewrite it.
- **18.10** A payment for an external Offering is a cost of the internal buyer. It is not revenue of the organization.
- **18.12** When a cost comes from an agreement with an external party, an internal Node can buy an external Offering through a Purchase. The cost then names its seller and its terms. A cost from an external party is recorded once: directly or through a Purchase.
- **18.18** A manual sale paid by an internal Node records the payer's cost reading as a Fixed Cost, Offering COGS or General COGS; no default applies.

### Record a Direct Transfer

- **6.1** An external Node may act as a Contract party, Purchase buyer, seller of its external Offerings, investor, holder of another Node’s equity, Revenue Split destination, lender or borrower.
- **14.20** A Revenue Split never routes a Direct Transfer.
- **15.23** A payout of retained revenue to a constructor is recorded as a Direct Transfer from the contract node to that constructor. O2A defines no payout formula and guarantees neither a payout nor its time.
- **16.19** Each amount released is recorded as a Direct Transfer from each investor that pays it to the investee; the investor parts add up to that amount.
- **18.19** Direct Transfer classifies capital or another Node transfer without P&L effect, including Investment disbursements and Joint Venture payouts of retained revenue.
- **18.20** A Direct Transfer changes Wallet balances and never appears in a P&L.
- **18.21** A Direct Transfer can be marked as a loan: the Node that receives it, the borrower, then owes its amount to the Node that makes it, the lender.
- **18.22** A Direct Transfer that records an amount released by an Investment, a payout of retained revenue, the repayment of a loan or the payment of its interest is never a loan.
- **18.23** A loan can state a repayment date, the date by which the borrower repays its amount and pays any interest.
- **18.24** A loan can state its interest: a fixed amount that the borrower pays to the lender on top of the amount of the loan.
- **18.25** The repayment of the amount of a loan is recorded as one or more Direct Transfers from the borrower to the lender; each names the loan it repays.
- **18.26** The payment of the interest of a loan is recorded as one or more Direct Transfers from the borrower to the lender; each names the loan whose interest it pays.

### Record a manual sale

- **13.3** A seller is the Node that sells through a Purchase or a manual sale.
- **14.17** A manual sale carries its own tags.
- **18.14** A manual sale is a recorded fixed-amount payment that an internal Node receives from another Node, naming no sold Offering and no Contract.
- **18.15** A manual sale lands on the default Wallet of the selling Node.
- **18.16** Revenue from a manual sale belongs to the selling Node and to none of its Offerings.
- **18.17** An external Node cannot be the seller in a manual sale.
- **18.18** A manual sale paid by an internal Node records the payer's cost reading as a Fixed Cost, Offering COGS or General COGS; no default applies.

## P&L

### Read a P&L

- **17.22** When an implementation depreciates a cost marked as CAPEX, a P&L reads only the parts that fall in its period, and the parts add up to the whole cost.
- **18.2** A payment under a Purchase is recorded once. An internal seller reads it as revenue and an internal buyer reads it as a cost.
- **18.11** An external Offering has no P&L reading of its own; the buyer's P&L reads the payments made for it.
- **19.2** Revenue, cost totals, gross margin, net margin and margin percentages of a P&L are derived values.
- **19.3** Organization-level readings exclude external Nodes.
- **19.21** The total COGS of an Offering is its Offering COGS plus the General COGS allocated to it.
- **19.22** The gross margin of an Offering is its revenue minus its total COGS.
- **19.23** The net margin of an Offering is its gross margin minus the Fixed Costs attributed to it.
- **19.26** The gross margin of a Node is its revenue minus the Offering COGS of its Offerings and the General COGS allocated to them.
- **19.27** The net margin of a Node is its gross margin minus its Fixed Costs, including those attributed to its Offerings.
- **19.28** A margin is read as an amount and as a percentage of the corresponding revenue. With zero revenue the percentage is undefined.
- **19.34** A P&L objective serves comparison only: it never changes how a P&L is calculated and it is never a recorded value.

### Read the revenue of an Offering or a Node

- **9.48** The seller amounts pass through into the buyer's cost and are never revenue of the intermediary.
- **15.22** The revenue that a Joint Venture retains, and the costs of its contract node, are read in the P&L of that contract node, as for any other Node.
- **19.4** Revenue that a Revenue Split routes away reduces the revenue of the Offering or Node on whose Wallet it arrived; that Offering or Node reads its net revenue, after the routed amounts.
- **19.5** An internal Node reads an amount routed to its default Wallet as shared revenue, separate from the sales of its own Offerings.
- **19.6** An amount routed to an Offering Wallet is shared revenue of that Offering, read apart from its sales, and counts in that Offering's margin.
- **19.7** Shared revenue that another Revenue Split routes onward reduces the shared revenue of the Offering or Node that passes it on.
- **19.8** A routed amount keeps the reference to the Offering whose sale produced it; an amount routed from a manual sale names no Offering.
- **19.9** A P&L reads the routed amounts as they were recorded; it neither performs nor recalculates a Revenue Split.
- **19.20** The revenue of an Offering is the revenue of its sales, less what Revenue Splits route away from its Offering Wallet, plus the shared revenue routed to its Offering Wallet.
- **19.24** The revenue of a Node is the revenue of its Offerings, plus its revenue that belongs to no Offering, plus the shared revenue routed to its default Wallet.
- **19.25** The revenue of Root also includes the part of each Bundle's revenue that the Bundle's Revenue Split leaves unallocated.

### Divide the general pool among Offerings

- **17.13** General COGS is never also counted as a Fixed Cost.
- **19.10** When a P&L is read, the general pool is divided among the Node’s Offerings by the Node’s allocation method.
- **19.11** O2A defines four allocation methods: Proportional to revenue, Equal split, Proportional to headcount and Weighted.
- **19.12** A Node that states no allocation method uses Proportional to revenue.
- **19.13** The amounts allocated to the Offerings and the amount left unallocated always add up to the general pool.
- **19.14** General COGS that the allocation assigns to no Offering, for example because no Offering of the Node takes part, stays a separate line of the Node's P&L. It reduces no margin.
- **19.15** Proportional to revenue divides the general pool in proportion to the net revenue of each Offering that takes part in the allocation.
- **19.16** Equal split gives the same share of the general pool to each Offering that takes part in the allocation.
- **19.17** Proportional to headcount divides the general pool in proportion to the allocation headcount stated on each Offering that takes part.
- **19.18** The allocation headcount of an Offering serves only this method. It is distinct from the employee headcount of a Node.
- **19.19** Weighted divides the general pool by a weight in basis points stated for each Active Offering of the Node; the weights total exactly 10,000 basis points.

### Set a P&L objective

- **19.29** A P&L objective is a target margin that CA-PLMGMT may set for one Unit Type at one Node Lifecycle Stage.
- **19.30** Each pair of Unit Type and Node Lifecycle Stage has at most one P&L objective.
- **19.31** A P&L objective names one margin, gross or net, and is a percentage of the corresponding revenue.
- **19.32** An objective of zero means break-even, a negative objective accepts a loss and a positive objective sets a profit target.
- **19.33** An absent P&L objective is not an objective of zero.
- **19.34** A P&L objective serves comparison only: it never changes how a P&L is calculated and it is never a recorded value.

## Cap Table

### Change equity

- **15.16** The first Cap Table of a contract node is the Cap Table allocation of its Joint Venture. Every holder of that first Cap Table is a constructor.
- **15.18** After its creation, the equity of a contract node changes only through an Investment in that Node and the Milestones of that Investment.
- **16.6** An Investment sets an explicit resulting Cap Table allocation when it becomes Signed.
- **20.3** Cap Table holders may be Nodes or individual persons; a Person holder is not a Node, while an outside legal entity uses an external Node.
- **20.5** A Cap Table totals exactly 10,000 basis points, while Revenue Split destinations total at most 10,000.
- **20.6** A Cap Table changes in four ways only: its first allocation at the creation of its Node, a direct edit, an Investment, and a Milestone of an Investment that moves equity.
- **20.7** A new internal Node other than Root or a contract node holds all of its own equity, unless its first allocation states otherwise.
- **20.8** That first allocation can give the equity to the Parent of the Node or to Root, or divide it among several holders.
- **20.9** At its creation, Root holds all of its own equity.
- **20.10** Every equity change retains attributable history of what changed, when, between which holders and under which Contract or Milestone.
- **20.11** Equity is independent of revenue allocation and operating hierarchy; an equity change moves no cash and contributes no P&L revenue, cost or margin.
- **20.12** While an Investment is Active on a Node, the equity of that Node changes only through that Investment and its Milestones.
- **20.13** A Milestone that moves equity moves it from holder to holder among the existing holders, the investors and the investee of its Investment.
- **20.14** A Cap Table can be edited directly only while no Investment is Active on its Node; the Cap Table of a contract node is never edited directly.
