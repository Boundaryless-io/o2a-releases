# Configuration

*Configuration* is the process by which an organization tailors O2A to its structure. An organization writes its choices in **Configuration Artifacts**, one per area, and O2A holds only the rules. O2A leaves the form of an artifact open to those that implement O2A. Each artifact needs to hold all the details needed for the organization's configuration for its area. In our work, configuration usually follows an analysis of current practice and generalizes what works into types and rules, so that a new unit or Offering does not reinvent them.

The page opens with a table of the seven kinds of Configuration Artifact and an example of Unit Types. Each kind has a name and a short code, such as Customers and Needs (CA-CUSNED). The statements use the codes. It then shows the states Draft, Validated and Iterated, and the order that the dependencies between artifacts set: an artifact is **unlocked** only when every artifact it depends on is Validated or Iterated. A figure draws these dependencies. In our work, the typical cycle runs from customers and Unit Types to Offering Taxonomy Types, P&L and shared services.

The page also presents *Customer types and Needs*, which describe whom the organization aims to serve and what it aims to address, and shows what happens when an organization does not write Unit Lifecycle (CA-UNILIF): one supplied implicit stage then counts as its Validated state for unlocking P&L Management (CA-PLMGMT) and Go-to-Market Access (CA-GTMACC). The page closes with the minimum: an organization is **operational** only when Customers and Needs, Unit Types and Hierarchy, Offering Taxonomy Types and P&L Management are Validated or Iterated.

The examples use [the example company](12-the-example-company.md), which presents who is who and the numbers. Nodes, Offerings and Contracts, which follow, need their configuration basis first. Several terms on this page are explained on later pages: [Unit Type](07-nodes.md#what-a-unit-type-is), [Root](07-nodes.md#root-and-the-tree-of-nodes), [external Node](07-nodes.md#nodes-outside-the-organization), [hierarchy permissions](07-nodes.md#who-may-be-parent-of-whom), [Node Lifecycle Stage](07-nodes.md#the-stage-of-a-node) and [business equation](08-offerings-and-composition.md#prices-on-a-billable-interface).

### Seven kinds of Configuration Artifact

- **3.1** O2A defines seven kinds of Configuration Artifact.
- **3.2** Unit Types and Hierarchy (CA-UNITYP) configures the Unit Types and their hierarchy permissions.
- **3.3** Unit Lifecycle (CA-UNILIF) configures Node Lifecycle Stages for each Unit Type: the stages an organization uses to describe its Nodes.
- **3.4** Customers and Needs (CA-CUSNED) is the Configuration Artifact that defines an organization's customer-segment types and need categories.
- **3.5** Offering Taxonomy Types (CA-OFFTAX) configures the organization's classifications of Offerings, the catalog items it makes available.
- **3.6** P&L Management (CA-PLMGMT) configures how the organization governs profit and loss by Unit Type and Node Lifecycle Stage.
- **3.7** Shared Services (CA-SHRSVC) configures payment parameter defaults for services shared within the organization.
- **3.8** Go-to-Market Access (CA-GTMACC) governs which Unit Types may offer to external Nodes and at which Node Lifecycle Stages.

> **Example · What the organization writes in each artifact**
>
> The company writes its own values in each of the seven Configuration Artifacts.
>
> CA-UNITYP: four Unit Types, each a category of Nodes with common rules. "Corporate units", the Unit Type of Root, permits children and no parent, so only Root can have it. "App units" permits a parent and children. "Platform units" and "Shared service units" permit a parent and no children, and "Shared service units" is the only Unit Type that permits shared-service provision.
>
> CA-UNILIF: the stages "Launch", "Growth" and "Scale" for "App units", and one stage, "Running", for each of the other three Unit Types.
>
> CA-CUSNED: the Customer type "Hotels" and the Needs "Take bookings online" and "Plan staff shifts".
>
> CA-OFFTAX: among its Offering Taxonomy Types, "Applications", with default equation [Per seat](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families), sold by Nodes of Unit Type "App units"; "Platform services", with default equation [Unit based](08-offerings-and-composition.md#the-metered-usage-family), sold by Nodes of Unit Type "Platform units"; "Integration services", with default equation [Fixed price per scope](08-offerings-and-composition.md#the-work-and-delivery-family), sold by Nodes of Unit Types "App units" and "Platform units". Other types, such as "Suites" and "Packages", appear later in the examples.
>
> CA-PLMGMT: three P&L objectives for "App units": a gross margin of minus 20 percent at the stage "Launch", a net margin of zero at "Growth" and a net margin of 15 percent at "Scale".
>
> CA-SHRSVC: a default amount of 10 euros per employee for shared-service Offerings that select [Fixed per Employee](08-offerings-and-composition.md#how-a-shared-service-is-charged).
>
> CA-GTMACC: Nodes of Unit Type "App units" may offer to external Nodes at the stages "Growth" and "Scale", Nodes of Unit Types "Platform units" and "Corporate units" at the stage "Running", and Nodes of "Shared service units" at no stage.
>
> These rules are written once for each Unit Type and hold for every Node of that type. Today the Booking Team, the Messaging Team and the Reviews Team are Nodes of "App units", the Technology Department is the Node of "Platform units", the Human Resources Department and the Legal Department are the Nodes of "Shared service units", and the head office is the Node of "Corporate units". The Insights Venture and the Analytics Venture, created later by Joint Ventures, are Nodes of "App units" too.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-configuration-2.dark.svg">
<img src="figures/fb-configuration-2.svg" alt="Seven Configuration Artifacts" width="800">
</picture>

**Figure 10 · Seven Configuration Artifacts** · [Legend](13-how-to-read-the-figures.md)

Each row is one of the seven Configuration Artifacts: its code above its name, then what O2A says it configures. The hatched column carries the point: the values the company writes in each artifact. They run from its four Unit Types, each a category of Nodes with common rules, to the Unit Types that may offer to external Nodes at given stages, and include the default equations of "Applications" and "Platform services" and the three P&L objectives of "App units". The table leaves out the company's other Offering Taxonomy Types, the hierarchy permissions and the order of configuration.

### States of a Configuration Artifact

- **3.9** The configuration governance state set is exactly Draft, Validated and Iterated.
- **3.10** In Draft, configuration rules and structure are being defined.
- **3.11** A Draft artifact exists as authored configuration but does not unlock dependent areas.
- **3.12** A Validated artifact has been confirmed and actively governs behavior.
- **3.13** An Iterated artifact has been refined at least once after validation and governs behavior as a Validated artifact does.

> **Example · CA-UNITYP from Draft to Iterated**
>
> While the organization defines its Unit Types, CA-UNITYP is in Draft. It already holds "Corporate units", "App units", "Platform units" and "Shared service units" as authored configuration, but CA-UNILIF, which depends on it, stays locked. When the organization confirms it, CA-UNITYP becomes Validated, governs behavior and unlocks CA-UNILIF. Later the organization adds a fifth Unit Type, "Lab units": CA-UNITYP is now Iterated, governs behavior as a Validated artifact does, and CA-UNILIF stays unlocked. Because CA-UNILIF is written explicitly, it must then supply a lifecycle definition for "Lab units" too.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-configuration-4.dark.svg">
<img src="figures/fb-configuration-4.svg" alt="States of a Configuration Artifact" width="800">
</picture>

**Figure 11 · States of a Configuration Artifact** · [Legend](13-how-to-read-the-figures.md)

Read left to right along the time rail. CA-UNITYP is in Draft with four Unit Types authored, Validated once confirmed, and Iterated once "Lab units" is added. The lower row shows CA-UNILIF, which depends on CA-UNITYP: the dashed box and connector mark it locked while CA-UNITYP is in Draft, and it is unlocked in the two later states. The hatch spans Validated and Iterated, the two states that govern behavior, with Iterated governing as Validated does. The figure leaves open how the lifecycle stages for "Lab units" enter CA-UNILIF.

### The order of configuration

- **3.14** A Configuration Artifact is unlocked only when every artifact it depends on is Validated or Iterated.
- **3.15** CA-CUSNED and CA-UNITYP depend on no other artifact.
- **3.16** CA-OFFTAX depends on CA-CUSNED and CA-UNITYP.
- **3.17** CA-UNILIF depends on CA-UNITYP.
- **3.18** CA-PLMGMT depends on the effective CA-UNILIF basis, explicit or implicit.
- **3.19** CA-SHRSVC depends on CA-PLMGMT.
- **3.20** CA-GTMACC depends on CA-CUSNED, CA-UNITYP and the effective CA-UNILIF basis.

> **Example · Units, then offerings, then shared services**
>
> The organization starts with its units and its customers: CA-UNITYP and CA-CUSNED depend on no other artifact. While CA-CUSNED is Validated and CA-UNITYP is still in Draft, CA-OFFTAX stays locked; once both are Validated or Iterated, it unlocks and the organization writes "Applications" and "Platform services". A Validated CA-UNITYP also unlocks CA-UNILIF, and a Validated CA-UNILIF unlocks CA-PLMGMT and, with CA-CUSNED and CA-UNITYP already Validated, CA-GTMACC. CA-SHRSVC, which will hold the payment methods and defaults for shared services such as the payroll service, stays locked until CA-PLMGMT is Validated or Iterated.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-config-order.dark.svg">
<img src="figures/fig-config-order.svg" alt="The order of configuration" width="800">
</picture>

**Figure 12 · The order of configuration** · [Legend](13-how-to-read-the-figures.md)

The columns are the levels, read left to right. Each arrow runs from an artifact to an artifact that depends on it, with one arrow per dependency and an orange dot where it starts. The hatched frame holds the two artifacts that depend on no other. The dashed box is CA-UNILIF, whose explicit authoring is optional: when it is omitted, an implicit basis of one supplied stage counts as its Validated state for unlocking CA-PLMGMT and CA-GTMACC. The figure does not show the governance state of any artifact, the minimally required basis, or which stage the implicit basis uses.

### Authoring the Unit Lifecycle

- **3.21** CA-UNILIF configures Node Lifecycle Stages per Unit Type.
- **3.22** The selected configuration supplies one lifecycle definition per Unit Type.
- **3.23** Explicit authoring of CA-UNILIF is optional.
- **3.24** An omitted CA-UNILIF uses one supplied implicit stage after the Validated Unit Type prerequisite.
- **3.25** That permitted implicit basis counts as the effective Validated CA-UNILIF state for unlocking CA-PLMGMT and CA-GTMACC.
- **3.26** An explicit CA-UNILIF Draft is not an omitted artifact.

> **Example · An omitted Unit Lifecycle**
>
> In a variant of the case, the organization does not write CA-UNILIF. Once CA-UNITYP is Validated, the configuration uses one supplied implicit stage, and that implicit basis counts as a Validated CA-UNILIF: CA-PLMGMT unlocks, and with CA-CUSNED Validated, so does CA-GTMACC. In this variant the stages "Launch", "Growth", "Scale" and "Running" do not exist, so P&L objectives and go-to-market access can refer only to the supplied implicit stage. Suppose instead that the organization had started a CA-UNILIF with the stages "Launch" and "Growth" for "App units" and left it in Draft. That Draft is not an omitted artifact, so CA-PLMGMT and CA-GTMACC would stay locked.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-configuration-6.dark.svg">
<img src="figures/fb-configuration-6.svg" alt="An omitted Unit Lifecycle" width="800">
</picture>

**Figure 13 · An omitted Unit Lifecycle** · [Legend](13-how-to-read-the-figures.md)

Each row is one case of CA-UNILIF, and the box at the right says whether CA-PLMGMT and CA-GTMACC unlock. The hatched box is the point: when CA-UNILIF is omitted, one supplied implicit stage counts as its Validated state. A Draft with the stages Launch and Growth for "App units" is authored configuration and keeps both locked. The bottom line gives what every case shares, CA-UNITYP and CA-CUSNED Validated. The figure leaves open which stage the implicit basis uses, and leaves out the Iterated state, which unlocks as Validated does.

### Customer types and Needs

- **3.27** Providing value to customers is the organization's primary collective outcome because it provides the means to sustain the organization over time.
- **3.28** Customer types and Needs describe whom the organization aims to serve and what it aims to address.
- **3.29** A Customer type is a customer segment configured in CA-CUSNED.
- **3.30** A Need is a Need category configured in CA-CUSNED. Need category is another name for a Need.
- **3.31** A Need may identify the Customer type that has it.
- **3.32** Customer types and Needs are authored in CA-CUSNED and referenced from the Offering graph.
- **3.33** O2A describes Customer types and Need categories, not individual accounts.

> **Example · Hotels and their Needs**
>
> CA-CUSNED holds one Customer type, "Hotels", and two Needs, "Take bookings online" and "Plan staff shifts". The Need "Take bookings online" identifies "Hotels" as the Customer type that has it; "Plan staff shifts" identifies none. From the Offering graph, an [Addresses Relation](08-offerings-and-composition.md#relations-outside-the-structural-plane) connects the booking app to "Take bookings online". The hotel that buys the booking app is an external Node that names the Customer type "Hotels"; it appears nowhere in CA-CUSNED.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-configuration-3.dark.svg">
<img src="figures/fb-configuration-3.svg" alt="Customer types and Needs" width="800">
</picture>

**Figure 14 · Customer types and Needs** · [Legend](13-how-to-read-the-figures.md)

The upper dashed frame is CA-CUSNED. It holds the Customer type "Hotels" and two Needs. "Take bookings online" identifies "Hotels"; the link is optional, so "Plan staff shifts" identifies no Customer type. From the Offering graph below, an Addresses Relation connects the booking app to "Take bookings online". The hotel is an external Node outside the frame and names "Hotels". The hatch marks the Customer type, a segment that the account names. The account itself never enters the configuration. The figure leaves out the hotel's Purchase, Coverage and the other Relation types.

### The required configuration basis

- **3.34** CA-CUSNED, CA-UNITYP, CA-OFFTAX and CA-PLMGMT form the minimally required configuration basis.
- **3.35** An organization is operational only when each artifact of its minimally required configuration basis is Validated or Iterated.
- **3.36** Nodes, Offerings and Contracts can be created only after their governing configuration basis exists.
- **3.37** CA-SHRSVC is required to create shared-service Offerings.
- **3.38** CA-GTMACC is required where access to external buyers needs governance.

> **Example · From the basis to operations**
>
> While CA-PLMGMT is still in Draft, the organization is not operational, even though CA-CUSNED, CA-UNITYP and CA-OFFTAX are Validated. Once CA-PLMGMT is Validated too, each artifact of its minimally required configuration basis is Validated or Iterated, which is what being operational requires. To create the payroll service, a shared-service Offering of the Human Resources Department, the organization also needs CA-SHRSVC. Because it wants to govern which Unit Types may offer to external Nodes such as the hotel, it also needs CA-GTMACC. It says that Nodes of Unit Type "App units" may offer to them at the stages "Growth" and "Scale", and Nodes of "Platform units" and "Corporate units" at the stage "Running". Every Node of "App units" is at the stage "Growth" today, so the Booking Team, the Messaging Team and the Reviews Team may all offer to external Nodes such as the hotel.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-configuration-7.dark.svg">
<img src="figures/fb-configuration-7.svg" alt="The required configuration basis" width="800">
</picture>

**Figure 15 · The required configuration basis** · [Legend](13-how-to-read-the-figures.md)

The hatched frame holds the four artifacts of the minimally required configuration basis. Each is shown Validated, and CA-PLMGMT reads Validated after Draft: only now can the organization be operational. The dashed box is CA-UNILIF, outside the basis, whose explicit authoring is optional; CA-PLMGMT depends on its effective basis, explicit or implicit. The two boxes at the bottom right are also required: CA-SHRSVC to create the payroll service, and CA-GTMACC where access to external buyers needs governance. The figure leaves out the other dependencies and the stages CA-GTMACC sets, which the text leaves open.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fp-ca-table.dark.svg">
<img src="figures/fp-ca-table.svg" alt="The seven Configuration Artifacts" width="800">
</picture>

**Figure 16 · The seven Configuration Artifacts** · [Legend](13-how-to-read-the-figures.md)

Each row is one of the seven Configuration Artifacts, with its code above its name, the area it configures, and the artifacts it depends on, each Validated or Iterated before the row unlocks. Each row comes after every artifact it depends on. The hatched rows are the two artifacts that depend on no other, where configuration starts. "Explicit or implicit" marks the CA-UNILIF basis that CA-PLMGMT and CA-GTMACC rely on. The table leaves out the governance state of each artifact, the Draft state, which unlocks nothing, and which stage the implicit basis supplies.
