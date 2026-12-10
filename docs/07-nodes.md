# Nodes

A **Node** is an organizational unit: a team, a department, a business unit, a subsidiary, a shared vehicle or another discrete organizational group. Within its rules, a Node can own resources, provide services and enter Contracts. A natural person is never a Node. A Node can record how many employees it has, and a person can hold equity in an internal Node as a Person holder of its Cap Table. O2A does not describe who in a Node is responsible for what.

This page builds the organization from the top. **Root** is the Node whose existence defines the organization, and the internal Nodes form a tree below it, of any depth. An **external Node** represents a party outside the organization and stays outside the tree, with the roles it may take. Each internal Node belongs to exactly one **Unit Type**, which the organization configures and which says who may be Parent of whom. Each Unit Type selects one of the five **Node archetypes** that O2A defines. Three of them, Core, Supporting and Generic, name kinds of unit on which several schools of organization design converge.

The page ends with the life of Root, the stage of a Node and what changes when a Node moves under a new Parent.

The examples use Cap Tables, basis points, Wallets and Revenue Splits before the pages that define them: see [What a Cap Table records](10-payments-equity-and-results.md#what-a-cap-table-records), [Wallets and the unit of account](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) and [What a Revenue Split is](09-contracts.md#what-a-revenue-split-is). The examples use [the example company](12-the-example-company.md), which presents who is who and the numbers. Offerings & Composition follows.

## The organization

### What a Node is

- **4.1** A Node denotes an organizational unit.
- **4.2** A Node can represent a team, department, business unit, subsidiary, shared vehicle or another discrete organizational group.
- **4.3** A Node can own resources, provide services and enter Contracts, subject to its applicable rules.
- **4.4** A Node can record its employee headcount.
- **4.5** A natural person is never a Node.

> **Example · The Booking Team is a Node, the unit lead is not**
>
> The Booking Team is a Node, a business unit of the company, and records an employee headcount of 5. It owns the booking app and enters Contracts, such as the Purchase in which it sells the booking app to the hotel. The Human Resources Department, another Node, provides the payroll service to the Booking Team. The unit lead holds 3,000 basis points (30%) of the Booking Team's Cap Table as a Person holder: a natural person, and a natural person is never a Node.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-1.dark.svg">
<img src="figures/fb-organization-1.svg" alt="What a Node is" width="800">
</picture>

**Figure 17 · What a Node is** · [Legend](13-how-to-read-the-figures.md)

The hatched box is the Booking Team, a Node: a business unit with an employee headcount of 5. The plain line from the Human Resources Department, another Node, is its provision of the payroll service. The Booking Team owns the booking app and enters a Contract, the Purchase in which the hotel, an external Node, is the buyer. Bottom left, the unit lead holds 3,000 basis points (30%) of its Cap Table as a Person holder: a natural person, never a Node. The dashed strip lists other forms of Node. The figure leaves out its Unit Type.

### Root and the tree of Nodes

- **4.6** An organization is defined by the existence of its Root.
- **4.7** Every organization has one Root.
- **4.8** The organization Root is itself a Node.
- **4.9** Root always occupies the top of the operating hierarchy.
- **4.10** The internal operating hierarchy is a rooted, acyclic tree of arbitrary depth.
- **4.11** The organization root remains parentless.
- **4.12** An ordinary internal non-root Node without an explicit parent is a direct child of Root.

> **Example · The head office is the one Root**
>
> The company is an organization defined by the existence of its Root, and it has one Root: its head office. The head office is itself a Node, and its Unit Type is "Corporate units", which only Root can have. It sits at the top of the operating hierarchy and has no Parent. The Booking Team, the Messaging Team and the Reviews Team, Nodes of "App units", name no Parent, so each is a direct child of Root; the Technology Department, a Node of "Platform units", and the Human Resources Department and the Legal Department, Nodes of "Shared service units", are direct children of Root too. A Node under the Booking Team would sit on a third level, and the tree can go deeper still, as far as the Unit Types permit.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-1.dark.svg">
<img src="figures/fig-1.svg" alt="The tree of Nodes" width="800">
</picture>

**Figure 18 · The tree of Nodes** · [Legend](13-how-to-read-the-figures.md)

The dashed frame is the organization, which exists through its one Root, the head office: the hatched box, a Node with no Parent above it. A plain line marked Parent joins Root to each of its six children. None names a Parent, so each is a direct child, and each row gives its Unit Type: three Nodes of "App units", one of "Platform units", two of "Shared service units". The dashed slot marks that the tree can go deeper where the Unit Types permit. The figure leaves out external Nodes and equity.

### Nodes outside the organization

- **4.13** An external Node represents a party outside the Root organization and stays outside its operating hierarchy.
- **4.14** An external Node has no parent.
- **4.15** An external Node has no child.
- **4.16** Root is never external.

> **Example · The hotel and the cloud provider stand outside**
>
> The hotel that buys the booking app and the cloud provider that sells cloud capacity are external Nodes. Each represents a party outside the organization and stays outside its operating hierarchy: neither has a Parent, and neither has a child. The head office is Root and sits at the top of that hierarchy, with the Booking Team, the Technology Department and the Human Resources Department among its children. Root is never external.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-3.dark.svg">
<img src="figures/fb-organization-3.svg" alt="Nodes outside the organization" width="800">
</picture>

**Figure 19 · Nodes outside the organization** · [Legend](13-how-to-read-the-figures.md)

The dashed frame is the operating hierarchy. The head office is Root at its top, and plain lines marked Parent join it to three of its direct children: the Booking Team, the Technology Department and the Human Resources Department. The hatched region, outside the frame, holds the two external Nodes, the hotel that buys the booking app and the cloud provider that sells cloud capacity: no Parent, no child, and no line reaches them. Root carries the mark that it is never external. The figure leaves out the other children of Root and Unit Types.

## Unit Types and archetypes

### What a Unit Type is

- **5.1** A Unit Type is a category of Nodes defined by an organization, with common rules for Nodes of that type.
- **5.2** Each internal Node belongs to exactly one Unit Type.
- **5.3** Every internal Node references exactly one Unit Type in CA-UNITYP.
- **5.4** An external Node has no Unit Type.

> **Example · Seven Nodes, four Unit Types**
>
> The company's CA-UNITYP configures four Unit Types: "App units", "Platform units", "Shared service units" and "Corporate units". Each Unit Type sets common rules for its Nodes; "Shared service units", for example, permits shared-service provision. The Booking Team, the Messaging Team and the Reviews Team all reference "App units"; the Human Resources Department and the Legal Department reference "Shared service units"; the Technology Department references "Platform units" and the head office "Corporate units": seven Nodes, four Unit Types, exactly one Unit Type each. The Insights Venture and the Analytics Venture, created later by Joint Ventures, reference "App units" too. The cloud provider is an external Node and has no Unit Type.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-4.dark.svg">
<img src="figures/fb-organization-4.svg" alt="Four Unit Types in CA-UNITYP" width="800">
</picture>

**Figure 20 · Four Unit Types in CA-UNITYP** · [Legend](13-how-to-read-the-figures.md)

The hatched box is CA-UNITYP, which lists four Unit Types. Each is a category with common rules for its Nodes, and covers one Node or several: three Nodes reference "App units", two reference "Shared service units", and only Root can reference "Corporate units". A plain line marked references joins each Node to its one Unit Type. The figure shows only the rule the example names: Nodes of "Shared service units" may provide shared services. The cloud provider sits outside the frame, an external Node with no Unit Type. The other rules of each Unit Type stay out.

### Who may be Parent of whom

- **5.5** A Node can be Parent to other Nodes when the applicable Unit Types permit that relationship.
- **5.6** Each Unit Type explicitly states whether its Nodes may contain children.
- **5.7** Each Unit Type explicitly states whether its Nodes may have a parent.
- **5.8** Creation and parent reassignment require the parent’s Unit Type to permit children.
- **5.9** Creation and parent reassignment require the child’s Unit Type to permit a parent.
- **5.10** These hierarchy permissions also apply to an implicit Root parent.

> **Example · No children under a Node of "Shared service units"**
>
> In the company's CA-UNITYP, "Shared service units" states that its Nodes may not contain children, while "Corporate units" states that its Nodes may. No Node can be created with the Human Resources Department or the Legal Department as its Parent, and no Node can be moved under either. The Booking Team, the Messaging Team and the Reviews Team name no Parent, so each is a direct child of Root. The creation of each needed both permissions: "Corporate units" permits children and "App units" permits a parent.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-5.dark.svg">
<img src="figures/fb-organization-5.svg" alt="Who may be Parent of whom" width="800">
</picture>

**Figure 21 · Who may be Parent of whom** · [Legend](13-how-to-read-the-figures.md)

Root, the head office, sits at the top, and a Parent line runs from it to five of its direct children, because none names a Parent. A plain line marked references joins each Node, or group of Nodes, to its Unit Type. The hatched region holds the two permissions that creating a Node of "App units" needed: "Corporate units" permits children and "App units" permits a parent. They apply even though Root is the Parent only by default. "Shared service units" permits no children, so the dashed slot under the Legal Department stays empty. Other Unit Type settings stay out.

### What a Node archetype is

- **5.11** A Node archetype is a category defined by O2A that describes the general role of a Node.
- **5.12** Each Unit Type selects exactly one Node archetype.
- **5.13** Each internal Node has the Node archetype selected for its Unit Type.
- **5.14** Different Unit Types can select the same Node archetype.

> **Example · The Booking Team and the Messaging Team get Core from their Unit Type**
>
> The Unit Type "App units" selects the Node archetype Core, a category that O2A defines. The Booking Team and the Messaging Team both have the archetype Core because their Unit Type selects it, and neither makes a choice of its own. The Reviews Team has Core too, and so does any other Node of Unit Type "App units". A second Unit Type of the company could also select Core, since different Unit Types can select the same Node archetype.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-types.dark.svg">
<img src="figures/fig-types.svg" alt="Two types carry the configuration" width="800">
</picture>

**Figure 22 · Two types carry the configuration** · [Legend](13-how-to-read-the-figures.md)

The dashed line divides two planes: above it, what the organization chooses; below it, the categories O2A defines. Each plain line joins two things and reads along its label. The Booking Team and the Messaging Team both belong to the Unit Type "App units", which selects Core, so both have the Node archetype Core. The booking app has the Offering Taxonomy Type "Applications", which names Application and lists "App units". The hatched boxes are the two types that carry the configuration. Application permits four equations. The Reviews Team stays out.

### The five Node archetypes

- **5.15** The allowed node archetypes are Core, Supporting, Generic, Container and Unspecified.
- **5.16** The Core Node archetype describes revenue-generating Unit Types with differentiated value and P&L responsibility.
- **5.17** The Supporting Node archetype describes Unit Types that provide enabling capabilities to other Nodes.
- **5.18** The Generic Node archetype describes Unit Types that provide commodity services shared across the organization.
- **5.19** The Unspecified Node archetype is the explicit fallback when the Node archetype is not yet determined.
- **5.20** Core, Supporting, Generic and Unspecified describe Unit Types for analysis; none of them limits what the Nodes of a Unit Type may do.

> **Example · An archetype for each Unit Type**
>
> In the company's CA-UNITYP, "App units" selects the Node archetype Core, "Platform units" Supporting, "Shared service units" Generic and "Corporate units" Container. When the company later adds a fifth Unit Type, "Lab units", whose role it has not yet decided, "Lab units" selects Unspecified. Core, Supporting, Generic and Unspecified describe these Unit Types for analysis and limit nothing their Nodes may do. So the Booking Team, the Messaging Team and the Reviews Team are Core, the Technology Department is Supporting, and the Human Resources Department and the Legal Department are Generic. The Technology Department, whose archetype is Supporting, owns the data pipeline and sells it to the Booking Team through a Purchase, and the Human Resources Department, whose archetype is Generic, provides the payroll service.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-7.dark.svg">
<img src="figures/fb-organization-7.svg" alt="The five Node archetypes" width="800">
</picture>

**Figure 23 · The five Node archetypes** · [Legend](13-how-to-read-the-figures.md)

Each row is one of the five Node archetypes: what it describes, which Unit Type in the example selects it, and whether it limits what its Nodes may do. Core, Supporting, Generic and Unspecified describe Unit Types for analysis and limit nothing. "Lab units", added later with no Node yet, takes Unspecified. The hatched row is Container, the only archetype that limits something: the ownership of Offerings. Each Unit Type states for itself whether its Nodes may contain children: the Booking Team, a Core Node, becomes Parent of the Technology Department in Moving a Node.

### The Container archetype

- **5.21** A Container Node can contain child Nodes in the operating hierarchy; it does not require a child at creation.
- **5.22** Container is a Node archetype; Parent describes a relationship between Nodes.
- **5.23** Container is the only Node archetype that limits what its Nodes may do: it limits the ownership of Offerings.
- **5.24** A Container Node cannot own an Offering.
- **5.25** A Container Node cannot sell through a Purchase role that requires ownership of the sold Offering.
- **5.26** A Container Node may act as buyer, investor, investee, Revenue Split participant or equity holder when the other Contract rules permit.

> **Example · The head office as a Container**
>
> The Unit Type "Corporate units" selects the Node archetype Container, so the head office is a Container Node. It had no child when the organization was set up; later the Booking Team, the Technology Department and the Human Resources Department, among other Nodes, became its children, and Parent names that relationship between Nodes. As a Container, the head office owns no Offering, so it cannot be the seller in a Purchase that requires ownership of the sold Offering. There is an exception: as Root, it sells the Hotel suite, a Bundle the organization owns, on the organization's behalf (see [What a Bundle is](08-offerings-and-composition.md#what-a-bundle-is)). The head office also buys cloud capacity from the cloud provider through a Purchase of its own and receives a Revenue Split share of 500 basis points (5%) on its default Wallet. It is also the investor in the Investment that gives it 7,000 basis points (70%) of the Booking Team's Cap Table.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-8.dark.svg">
<img src="figures/fb-organization-8.svg" alt="The head office as a Container" width="800">
</picture>

**Figure 24 · The head office as a Container** · [Legend](13-how-to-read-the-figures.md)

The head office is a Container Node because its Unit Type, "Corporate units", selects the archetype Container. Parent lines join it to the Booking Team, the Technology Department and the Human Resources Department, its children after set-up. On the left are three roles it still takes: buyer of cloud capacity, a Revenue Split share of 500 basis points (5%), and investor with 7,000 basis points (70%) of the Cap Table of the Booking Team. The hatched box is the one limit of the archetype: the head office cannot own an Offering, nor sell one as owner in a Purchase.

## External Nodes

### The roles of an external Node

- **6.1** An external Node may act as a Contract party, Purchase buyer, seller of its external Offerings, investor, holder of another Node’s equity, Revenue Split destination, lender or borrower.
- **6.2** An external Node can own external Offerings.
- **6.3** An external Node can sell its external Offerings to internal Nodes through a Purchase.

> **Example · One external Node, several roles**
>
> The cloud provider is one external Node with several roles. It owns an external Offering, cloud capacity, and sells it to the Booking Team through a Purchase. It is the investor in an Investment in the Technology Department, whose resulting Cap Table gives it 1,000 basis points. It is also the destination of a Standalone Revenue Split that routes to it 300 basis points of the revenue landing on the data pipeline's Offering Wallet, to pay for its help in building the data pipeline, a contribution apart from the cloud capacity. That share is a payment to an external Node.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-9.dark.svg">
<img src="figures/fb-organization-9.svg" alt="One external Node, several roles" width="800">
</picture>

**Figure 25 · One external Node, several roles** · [Legend](13-how-to-read-the-figures.md)

The dashed frame holds the organization's own Nodes and the data pipeline's Offering Wallet, tied to the Technology Department that owns it. The hatched box is the cloud provider, an external Node; each orange label names a role it holds. Purchase is how the Booking Team buys cloud capacity. Investment gives the provider 1,000 basis points (10%) of the Technology Department's Cap Table. The line with a chevron is the Standalone Revenue Split: 300 basis points (3%) of the data pipeline's Offering Wallet go to the provider for its help. The Purchase amounts are left out.

### Customer type of an external Node

- **6.4** An external Node can name one Customer type from the organization's configuration. The Customer type says which customer segment the external Node belongs to.
- **6.5** An external Node that buys through a Purchase must name its Customer type.
- **6.6** An external Node that only invests, holds equity, is a Revenue Split destination, sells external Offerings, lends or borrows needs no Customer type.
- **6.7** A Customer type classifies an external Node and neither adds nor removes any of its roles.
- **6.8** A Customer type cannot be removed from the configuration while an external Node names it.

> **Example · The hotel names its Customer type**
>
> The hotel stands outside the organization: it is an external Node. It has no Unit Type. In a Purchase of the booking app, the hotel is the buyer and the Booking Team the seller. Because it buys through a Purchase, it must name its Customer type, "Hotels". The Purchase is Active. What the hotel pays under it lands on the booking app's Offering Wallet. The cloud provider sells cloud capacity, invests in the Technology Department and is the destination of a Revenue Split, but buys nothing, so it needs no Customer type.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-10.dark.svg">
<img src="figures/fb-organization-10.svg" alt="Customer type of an external Node" width="800">
</picture>

**Figure 26 · Customer type of an external Node** · [Legend](13-how-to-read-the-figures.md)

The top row is the Purchase. The hotel, an external Node with no Unit Type, buys the booking app from the Booking Team, and the Purchase is Active. The hatched box is the hotel as buyer: because it buys through a Purchase, it must name a Customer type from the configuration, here "Hotels". The line from the orange dot carries the hotel's payment to the booking app's Offering Wallet, which belongs to the Booking Team, the seller. The dashed frame lists roles that need no Customer type when an external Node holds only those. The amounts are left out.

## Change over time

### The life of Root

- **7.1** Root is created once, when the organization is set up.
- **7.2** Root receives its Unit Type when the organization is set up.
- **7.3** Root never terminates.

> **Example · The head office from set-up onward**
>
> The head office was created as Root once, when the organization was set up. At that moment it received its Unit Type, "Corporate units", and held all of its own equity. The Booking Team, the Technology Department, the Human Resources Department and the other internal Nodes came later, and the organization never creates a second Root. The head office never terminates.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-11.dark.svg">
<img src="figures/fb-organization-11.svg" alt="The life of Root" width="800">
</picture>

**Figure 27 · The life of Root** · [Legend](13-how-to-read-the-figures.md)

The ink rail is the time of Root. It starts at one socket, the set-up of the organization, and has no end: its dashed continuation runs off the canvas. The hatched box is Root, the head office, created once at that socket and given its Unit Type "Corporate units" there. The Booking Team, the Technology Department and the Human Resources Department share one dashed frame, "After set-up", because the text gives no order among them. The equity Root holds at its creation is left out.

### The stage of a Node

- **7.4** An internal Node has exactly one current Node Lifecycle Stage.
- **7.5** Each supplied Node Lifecycle Stage must belong to that Node's Unit Type.
- **7.6** Stage strings establish no global taxonomy, stage order or transition graph.

> **Example · The stages of "App units"**
>
> In the company's CA-UNILIF, the Unit Type "App units" has three Node Lifecycle Stages: "Launch", "Growth" and "Scale". They are one set for every Node of the type, and each Node has exactly one current stage: the Booking Team, the Messaging Team and the Reviews Team are all at "Growth", and no Node of the type is at "Launch" or "Scale" yet. None of them can take "Running", the stage configured for "Platform units", because each stage a Node is given must belong to its own Unit Type. The stage names set no order among the three stages and no transitions between them.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-12.dark.svg">
<img src="figures/fb-organization-12.svg" alt="The stage of a Node" width="800">
</picture>

**Figure 28 · The stage of a Node** · [Legend](13-how-to-read-the-figures.md)

The dashed frame is the company's CA-UNILIF, which configures Node Lifecycle Stages per Unit Type. Two sets show: Launch, Growth and Scale for "App units", and Running for "Platform units". The three stages of "App units" have no lines between them, because the names set no order and no transitions. The hatched box holds three Nodes of "App units": the Booking Team, the Messaging Team and the Reviews Team. Each has exactly one current stage, here Growth, from its own Unit Type. The dashed line from Running stops short of them, because Running belongs to another Unit Type.

### Moving a Node

- **7.7** Parent reassignment changes only the operating hierarchy.
- **7.8** Parent reassignment preserves equity.
- **7.9** Ownership and investment eligibility are not constrained by the operating hierarchy.

> **Example · The Technology Department moves under the Booking Team**
>
> The Technology Department, a direct child of Root, is moved under the Booking Team. The move needs two permissions: "App units" permits children and "Platform units" permits a parent. Only the operating hierarchy changes: the Technology Department's Cap Table keeps the same holders and basis points, and the Technology Department still owns the data pipeline. Which Nodes may invest in it, and in which Nodes it may invest, are also unchanged, since investment eligibility is not constrained by the operating hierarchy.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-organization-13.dark.svg">
<img src="figures/fb-organization-13.svg" alt="Moving a Node" width="800">
</picture>

**Figure 29 · Moving a Node** · [Legend](13-how-to-read-the-figures.md)

The move changes only the line from the Technology Department to its Parent. Before, a dashed line ending in a hollow circle runs to the head office, Root; after, a solid line runs to the Booking Team. The move is allowed because "App units" permits children and "Platform units" permits a parent. The hatched region holds what the move leaves as it was: the Cap Table with the same holders and basis points, the data pipeline the Technology Department still owns, and its investment eligibility, who may invest in it and where it may invest.
