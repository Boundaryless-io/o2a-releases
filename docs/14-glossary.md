# Glossary

This glossary gives the meaning of the terms the O2A Fundamentals use. Every entry rests on the ratified statements it cites: open them under the definition, or follow a number to the place where the statement sits on these pages. When an entry and a statement differ, the statement prevails.

## A

### <a id="g-acceptance"></a>acceptance

The step that makes a Milestone Reached. Accepting a Milestone records the time of acceptance and does not change the state of its Contract.

<details>
<summary>Statements 12.24, 12.23, 12.22</summary>

- [**12.24**](09-contracts.md#milestones-and-their-acceptance) Accepting a Milestone records the time of acceptance and does not change the state of its Contract. (Contracts, Milestones and their acceptance)
- [**12.23**](09-contracts.md#milestones-and-their-acceptance) Pending means the Milestone has not been accepted; Reached means it has been accepted. (Contracts, Milestones and their acceptance)
- [**12.22**](09-contracts.md#milestones-and-their-acceptance) Milestone states are Pending and Reached; the only transition is Pending → Reached. (Contracts, Milestones and their acceptance)

</details>

See also: [Milestone](#g-milestone), [Reached](#g-reached), [Pending](#g-pending), [Contract](#g-contract)

### <a id="g-accepted-scope"></a>accepted scope

For Fixed price per scope, a Reached Milestone of the Purchase. That Milestone names the scope.

<details>
<summary>Statement 13.10</summary>

- [**13.10**](09-contracts.md#scopes-as-purchase-milestones) For Fixed price per scope, an accepted scope is a Reached Milestone of the Purchase; that Milestone names the scope. (Contracts, Scopes as Purchase Milestones)

</details>

See also: [Fixed price per scope](#g-fixed-price-per-scope), [Reached](#g-reached), [Milestone](#g-milestone), [Purchase](#g-purchase)

### <a id="g-access-per-period"></a>Access per period

The family of business equations in which the buyer pays for access over the period. Its equations are Flat subscription, Per seat, Plan and Parametric subscription.

<details>
<summary>Statement 9.23</summary>

- [**9.23**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) In the Access per period family the buyer pays for access over the period; its equations are Flat subscription, Per seat, Plan and Parametric subscription. (Offerings & Composition, The Access per period and Hybrid families)

</details>

See also: [family](#g-family), [Flat subscription](#g-flat-subscription), [Per seat](#g-per-seat), [Plan](#g-plan)

### <a id="g-active"></a>Active

A Contract state that permits the concrete Contract's applicable effects. Active is also one of the four Offering states, and only Active Offerings accept new Purchases.

<details>
<summary>Statements 12.9, 10.23, 10.28</summary>

- [**12.9**](09-contracts.md#the-states-of-a-contract) Active permits the concrete Contract’s applicable effects; Terminated records completion or cancellation. (Contracts, The states of a Contract)
- [**10.23**](08-offerings-and-composition.md#the-life-of-an-offering) Offering states are Draft, Active, Deprecated and Retired. (Offerings & Composition, The life of an Offering)
- [**10.28**](08-offerings-and-composition.md#the-life-of-an-offering) Only Active Offerings accept new Purchases, including Bundles. (Offerings & Composition, The life of an Offering)

</details>

See also: [Contract](#g-contract), [lifecycle state](#g-lifecycle-state), [Offering state](#g-offering-state), [Offering](#g-offering)

### <a id="g-addresses"></a>Addresses

The Relation type that connects an Offering to a Need category. It belongs to the demand plane and is the only link between an Offering and a Need.

<details>
<summary>Statements 11.3, 11.21</summary>

- [**11.3**](08-offerings-and-composition.md#what-a-relation-is) A Relation connects an Offering to an Offering in a specified direction and with a specified type, except Addresses, which connects an Offering to a Need category. (Offerings & Composition, What a Relation is)
- [**11.21**](08-offerings-and-composition.md#relations-outside-the-structural-plane) Addresses belongs to the demand plane. It is the only link between an Offering and a Need. (Offerings & Composition, Relations outside the structural plane)

</details>

See also: [Relation type](#g-relation-type), [Offering](#g-offering), [Need](#g-need), [plane](#g-plane)

### <a id="g-aggregates"></a>Aggregates

A structural-plane Relation type. Each such Relation points from a seller Offering to the Offering of an intermediary.

<details>
<summary>Statements 11.10, 11.6, 11.4</summary>

- [**11.10**](08-offerings-and-composition.md#the-structural-plane) An Aggregates Relation points from a seller Offering to the Offering of an intermediary. (Offerings & Composition, The structural plane)
- [**11.6**](08-offerings-and-composition.md#the-structural-plane) Depends On, Composes Into, Instance Of and Aggregates belong to the structural plane. (Offerings & Composition, The structural plane)
- [**11.4**](08-offerings-and-composition.md#what-a-relation-is) O2A defines exactly eight Relation types: Depends On, Composes Into, Instance Of, Aggregates, Substitutable, Complements, Replaces and Addresses. (Offerings & Composition, What a Relation is)

</details>

See also: [Relation type](#g-relation-type), [seller Offering](#g-seller-offering), [intermediary Offering](#g-intermediary-offering), [intermediary](#g-intermediary), [plane](#g-plane)

### <a id="g-allocation-headcount"></a>allocation headcount

A headcount stated on an Offering and used only by the Proportional to headcount method. It is distinct from the employee headcount of a Node.

<details>
<summary>Statements 19.18, 19.17</summary>

- [**19.18**](10-payments-equity-and-results.md#the-four-allocation-methods) The allocation headcount of an Offering serves only this method. It is distinct from the employee headcount of a Node. (Payments, equity and results, The four allocation methods)
- [**19.17**](10-payments-equity-and-results.md#the-four-allocation-methods) Proportional to headcount divides the general pool in proportion to the allocation headcount stated on each Offering that takes part. (Payments, equity and results, The four allocation methods)

</details>

See also: [Offering](#g-offering), [Proportional to headcount](#g-proportional-to-headcount), [Node](#g-node)

### <a id="g-allocation-method"></a>allocation method

The method by which a Node's general pool is divided among its Offerings when a P&L is read. O2A defines four: Proportional to revenue, Equal split, Proportional to headcount and Weighted.

<details>
<summary>Statements 19.10, 19.11</summary>

- [**19.10**](10-payments-equity-and-results.md#dividing-the-general-pool) When a P&L is read, the general pool is divided among the Node’s Offerings by the Node’s allocation method. (Payments, equity and results, Dividing the general pool)
- [**19.11**](10-payments-equity-and-results.md#dividing-the-general-pool) O2A defines four allocation methods: Proportional to revenue, Equal split, Proportional to headcount and Weighted. (Payments, equity and results, Dividing the general pool)

</details>

See also: [general pool](#g-general-pool), [Proportional to revenue](#g-proportional-to-revenue), [Equal split](#g-equal-split), [Proportional to headcount](#g-proportional-to-headcount), [Weighted](#g-weighted), [P&L](#g-p-and-l)

### <a id="g-api-token-metered"></a>API token metered

An Offering Archetype that permits the business equations Unit based, Tiered usage, Volume usage and Two part tariff. Its suggested default is Unit based.

<details>
<summary>Statements 9.65, 8.15</summary>

- [**9.65**](08-offerings-and-composition.md#what-each-offering-archetype-permits) API token metered permits Unit based, Tiered usage, Volume usage and Two part tariff. Its suggested default is Unit based. (Offerings & Composition, What each Offering Archetype permits)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [Offering Archetype](#g-offering-archetype), [business equation](#g-business-equation), [Unit based](#g-unit-based), [Tiered usage](#g-tiered-usage), [Volume usage](#g-volume-usage)

### <a id="g-application"></a>Application

An Offering Archetype that permits the business equations Per seat, Plan, Flat subscription and Cost pass through. Its suggested default is Per seat.

<details>
<summary>Statements 9.64, 8.15</summary>

- [**9.64**](08-offerings-and-composition.md#what-each-offering-archetype-permits) Application permits Per seat, Plan, Flat subscription and Cost pass through. Its suggested default is Per seat. (Offerings & Composition, What each Offering Archetype permits)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [Offering Archetype](#g-offering-archetype), [business equation](#g-business-equation), [Per seat](#g-per-seat), [Plan](#g-plan), [Flat subscription](#g-flat-subscription)

### <a id="g-authored-value"></a>authored value

A value that someone decides. Every value is authored, recorded or derived.

<details>
<summary>Statements 2.5, 2.4</summary>

- [**2.5**](05-language-configuration-implementation.md#authored-recorded-and-derived-values) Someone decides an authored value. (Language, configuration, implementation, Authored, recorded and derived values)
- [**2.4**](05-language-configuration-implementation.md#authored-recorded-and-derived-values) Every value is authored, recorded or derived. (Language, configuration, implementation, Authored, recorded and derived values)

</details>

See also: [recorded value](#g-recorded-value), [derived value](#g-derived-value)

## B

### <a id="g-base-dynamic"></a>base dynamic

*Also: base O2A dynamic*

Buying Offerings as inputs and reselling at an authored price. It uses Purchase contracts, costs tagged as COGS and the reseller's own price, and is not composition.

<details>
<summary>Statements 11.1, 11.2</summary>

- [**11.1**](08-offerings-and-composition.md#buying-inputs-and-reselling) Buying Offerings as inputs and reselling at an authored price is the base O2A dynamic, not composition. (Offerings & Composition, Buying inputs and reselling)
- [**11.2**](08-offerings-and-composition.md#buying-inputs-and-reselling) The base dynamic uses Purchase contracts, costs tagged as COGS and the reseller's own price. (Offerings & Composition, Buying inputs and reselling)

</details>

See also: [Offering](#g-offering), [Purchase](#g-purchase), [COGS](#g-cogs), [authored value](#g-authored-value)

### <a id="g-basis-point"></a>basis point

A basis point is one hundredth of a percentage point; 10,000 basis points equal 100 percent.

<details>
<summary>Statement 20.4</summary>

- [**20.4**](10-payments-equity-and-results.md#what-a-cap-table-records) A basis point is one hundredth of a percentage point; 10,000 basis points equal 100 percent. (Payments, equity and results, What a Cap Table records)

</details>

### <a id="g-billable-interface"></a>Billable Interface

A versioned commercial definition that configures one business equation and its terms for one Offering. It maps its configured terms and one billing period's inputs to an amount.

<details>
<summary>Statements 9.2, 9.6</summary>

- [**9.2**](08-offerings-and-composition.md#prices-on-a-billable-interface) A Billable Interface is a versioned commercial definition that configures one business equation and its terms for one Offering. (Offerings & Composition, Prices on a Billable Interface)
- [**9.6**](08-offerings-and-composition.md#prices-on-a-billable-interface) A Billable Interface maps its configured terms and one billing period's inputs to an amount. (Offerings & Composition, Prices on a Billable Interface)

</details>

See also: [business equation](#g-business-equation), [Interface terms](#g-interface-terms), [Offering](#g-offering), [billing period](#g-billing-period), [SLA](#g-sla)

### <a id="g-billing-period"></a>billing period

The recurring interval for which a Billable Interface defines its charge: a month, quarter, half-year or year.

<details>
<summary>Statements 9.4, 9.5</summary>

- [**9.4**](08-offerings-and-composition.md#prices-on-a-billable-interface) A billing period is the recurring interval for which a Billable Interface defines its charge. (Offerings & Composition, Prices on a Billable Interface)
- [**9.5**](08-offerings-and-composition.md#prices-on-a-billable-interface) A billing period is a month, quarter, half-year or year. (Offerings & Composition, Prices on a Billable Interface)

</details>

See also: [Billable Interface](#g-billable-interface)

### <a id="g-borrower"></a>borrower

The Node that receives a Direct Transfer marked as a loan. It owes the amount of the loan to the lender, repays it and pays any interest. An external Node may act as a borrower.

<details>
<summary>Statements 18.21, 18.23, 18.24, 6.1</summary>

- [**18.21**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A Direct Transfer can be marked as a loan: the Node that receives it, the borrower, then owes its amount to the Node that makes it, the lender. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.23**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A loan can state a repayment date, the date by which the borrower repays its amount and pays any interest. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.24**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A loan can state its interest: a fixed amount that the borrower pays to the lender on top of the amount of the loan. (Payments, equity and results, Direct Transfers outside the P&L)
- [**6.1**](07-nodes.md#the-roles-of-an-external-node) An external Node may act as a Contract party, Purchase buyer, seller of its external Offerings, investor, holder of another Node’s equity, Revenue Split destination, lender or borrower. (Nodes, The roles of an external Node)

</details>

See also: [loan](#g-loan), [lender](#g-lender), [repayment](#g-repayment), [interest](#g-interest), [Direct Transfer](#g-direct-transfer), [external Node](#g-external-node)

### <a id="g-bounded-recurring-stream"></a>bounded recurring stream

*Also: stream*

A disbursement with a total amount, a number of periods and a period type: month, quarter, half-year or year. Released, it pays the total divided by the number of periods in each period, then ends.

- **month** ([16.12](09-contracts.md#disbursements-and-recurring-streams))
- **quarter** ([16.12](09-contracts.md#disbursements-and-recurring-streams))
- **half-year** ([16.12](09-contracts.md#disbursements-and-recurring-streams))
- **year** ([16.12](09-contracts.md#disbursements-and-recurring-streams))

<details>
<summary>Statements 16.12, 16.18, 16.11</summary>

- [**16.12**](09-contracts.md#disbursements-and-recurring-streams) A bounded recurring stream has a total amount, a number of periods and a period type: month, quarter, half-year or year. (Contracts, Disbursements and recurring streams)
- [**16.18**](09-contracts.md#releasing-a-disbursement) A released stream pays, in each of its periods, the total amount divided by the number of periods, and ends after its last period. (Contracts, Releasing a disbursement)
- [**16.11**](09-contracts.md#disbursements-and-recurring-streams) A disbursement is a capital payment that an Investment schedules from one or more of its investors to the investee: a lump sum or a bounded recurring stream. (Contracts, Disbursements and recurring streams)

</details>

See also: [disbursement](#g-disbursement), [Investment](#g-investment)

### <a id="g-broker-marketplace"></a>Broker marketplace

An Offering Archetype that permits the business equations Percentage take and Transaction fee. Its suggested default is Percentage take.

<details>
<summary>Statements 9.67, 8.15</summary>

- [**9.67**](08-offerings-and-composition.md#what-each-offering-archetype-permits) Broker marketplace permits Percentage take and Transaction fee. Its suggested default is Percentage take. (Offerings & Composition, What each Offering Archetype permits)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [Offering Archetype](#g-offering-archetype), [business equation](#g-business-equation), [Percentage take](#g-percentage-take), [Transaction fee](#g-transaction-fee)

### <a id="g-building-block"></a>Building block

An Offering Archetype that permits the business equations Unit based, Per seat and Tiered usage. Its suggested default is Unit based.

<details>
<summary>Statements 9.62, 8.15</summary>

- [**9.62**](08-offerings-and-composition.md#what-each-offering-archetype-permits) Building block permits Unit based, Per seat and Tiered usage. Its suggested default is Unit based. (Offerings & Composition, What each Offering Archetype permits)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [Offering Archetype](#g-offering-archetype), [business equation](#g-business-equation), [Unit based](#g-unit-based), [Per seat](#g-per-seat), [Tiered usage](#g-tiered-usage)

### <a id="g-bundle"></a>Bundle

An Offering that is a flat composition of at least two Offerings sold together as one unit. Flat means that its components are sold together, in one sale. A Bundle can be a component of another Bundle. It inherits the general Offering model and belongs to the organization.

<details>
<summary>Statements 11.26, 11.27, 11.25, 11.29</summary>

- [**11.26**](08-offerings-and-composition.md#what-a-bundle-is) A Bundle is a flat composition of at least two Offerings sold together as one unit. (Offerings & Composition, What a Bundle is)
- [**11.27**](08-offerings-and-composition.md#what-a-bundle-is) A Bundle can be a component of another Bundle. (Offerings & Composition, What a Bundle is)
- [**11.25**](08-offerings-and-composition.md#what-a-bundle-is) A Bundle is an Offering and inherits the general Offering model. (Offerings & Composition, What a Bundle is)
- [**11.29**](08-offerings-and-composition.md#what-a-bundle-is) A Bundle belongs to the organization. (Offerings & Composition, What a Bundle is)

</details>

See also: [Offering](#g-offering), [organization](#g-organization)

### <a id="g-bundle-linked-revenue-split"></a>Bundle Linked Revenue Split

*Also: Bundle Linked*

The variant of Revenue Split created with its Bundle. Its source is the organization-owned Bundle Wallet, its destinations are component Offering Wallets, and its validity follows its Bundle lifecycle.

<details>
<summary>Statements 14.10, 14.8, 14.11</summary>

- [**14.10**](09-contracts.md#the-three-revenue-split-variants) Bundle Linked Revenue Split is created with its Bundle; its source is the organization-owned Bundle Wallet and its destinations are component Offering Wallets. (Contracts, The three Revenue Split variants)
- [**14.8**](09-contracts.md#the-three-revenue-split-variants) A Revenue Split has one of three variants: Standalone, Bundle Linked or Joint Venture. (Contracts, The three Revenue Split variants)
- [**14.11**](09-contracts.md#the-three-revenue-split-variants) The validity of a Bundle Linked Revenue Split follows its Bundle lifecycle and has no independent temporal validity. (Contracts, The three Revenue Split variants)

</details>

See also: [Revenue Split](#g-revenue-split), [Bundle](#g-bundle), [Bundle Wallet](#g-bundle-wallet), [Offering Wallet](#g-offering-wallet)

### <a id="g-bundle-offering-archetype"></a>bundle Offering Archetype

The tenth Offering Archetype that O2A defines. It permits all fourteen business equations, suggests no default equation and creates no Bundle behavior.

<details>
<summary>Statements 11.33, 11.35</summary>

- [**11.33**](08-offerings-and-composition.md#the-bundle-offering-archetype) O2A defines a tenth Offering Archetype, the bundle Offering Archetype. It limits no equation: it permits all fourteen business equations and suggests no default equation. (Offerings & Composition, The bundle Offering Archetype)
- [**11.35**](08-offerings-and-composition.md#the-bundle-offering-archetype) The bundle Offering Archetype creates no Bundle behavior. Bundle behavior comes only from composition. (Offerings & Composition, The bundle Offering Archetype)

</details>

See also: [Offering Archetype](#g-offering-archetype), [business equation](#g-business-equation), [default equation](#g-default-equation), [Bundle](#g-bundle)

### <a id="g-bundle-wallet"></a>Bundle Wallet

A Bundle Wallet is the Offering Wallet of a Bundle. The organization owns it.

<details>
<summary>Statements 17.6, 17.2, 14.10</summary>

- [**17.6**](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) A Bundle Wallet is the Offering Wallet of a Bundle. (Payments, equity and results, Wallets and the unit of account)
- [**17.2**](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) A Wallet is a balance container owned by an internal Node or, for a Bundle Wallet, the organization; it is a landing or source point for value flows. (Payments, equity and results, Wallets and the unit of account)
- [**14.10**](09-contracts.md#the-three-revenue-split-variants) Bundle Linked Revenue Split is created with its Bundle; its source is the organization-owned Bundle Wallet and its destinations are component Offering Wallets. (Contracts, The three Revenue Split variants)

</details>

See also: [Offering Wallet](#g-offering-wallet), [Bundle](#g-bundle), [Wallet](#g-wallet), [Bundle Linked Revenue Split](#g-bundle-linked-revenue-split), [organization](#g-organization)

### <a id="g-business-equation"></a>business equation

*Also: equation*

A definition of how quantities, parameters and conditions determine the amount owed for an Offering. O2A defines exactly fourteen, grouped in six families.

<details>
<summary>Statements 9.1, 9.17</summary>

- [**9.1**](08-offerings-and-composition.md#prices-on-a-billable-interface) A business equation defines how quantities, parameters and conditions determine the amount owed for an Offering. (Offerings & Composition, Prices on a Billable Interface)
- [**9.17**](08-offerings-and-composition.md#fourteen-equations-in-six-families) O2A defines exactly fourteen business equations, in six families. A family says what the buyer pays for. (Offerings & Composition, Fourteen equations in six families)

</details>

See also: [Offering](#g-offering), [family](#g-family)

### <a id="g-buyer"></a>buyer

*Also: Purchase buyer*

The Node that buys an Offering through a Purchase.

<details>
<summary>Statement 13.2</summary>

- [**13.2**](09-contracts.md#what-a-purchase-is) A buyer is the Node that buys an Offering through a Purchase. (Contracts, What a Purchase is)

</details>

See also: [Node](#g-node), [Offering](#g-offering), [Purchase](#g-purchase)

## C

### <a id="g-ca-cusned"></a>CA-CUSNED

*Also: Customers and Needs*

The Configuration Artifact, also called Customers and Needs, that defines an organization's customer-segment types and need categories: its Customer types and Needs.

<details>
<summary>Statements 3.4, 3.29, 3.30, 3.32</summary>

- [**3.4**](06-configuration.md#seven-kinds-of-configuration-artifact) Customers and Needs (CA-CUSNED) is the Configuration Artifact that defines an organization's customer-segment types and need categories. (Configuration, Seven kinds of Configuration Artifact)
- [**3.29**](06-configuration.md#customer-types-and-needs) A Customer type is a customer segment configured in CA-CUSNED. (Configuration, Customer types and Needs)
- [**3.30**](06-configuration.md#customer-types-and-needs) A Need is a Need category configured in CA-CUSNED. Need category is another name for a Need. (Configuration, Customer types and Needs)
- [**3.32**](06-configuration.md#customer-types-and-needs) Customer types and Needs are authored in CA-CUSNED and referenced from the Offering graph. (Configuration, Customer types and Needs)

</details>

See also: [Configuration Artifact](#g-configuration-artifact), [Customer type](#g-customer-type), [Need](#g-need)

### <a id="g-ca-gtmacc"></a>CA-GTMACC

*Also: Go-to-Market Access*

The Configuration Artifact, also called Go-to-Market Access, that governs which Unit Types may offer to external Nodes and at which Node Lifecycle Stages.

<details>
<summary>Statements 3.8, 3.1, 3.38</summary>

- [**3.8**](06-configuration.md#seven-kinds-of-configuration-artifact) Go-to-Market Access (CA-GTMACC) governs which Unit Types may offer to external Nodes and at which Node Lifecycle Stages. (Configuration, Seven kinds of Configuration Artifact)
- [**3.1**](06-configuration.md#seven-kinds-of-configuration-artifact) O2A defines seven kinds of Configuration Artifact. (Configuration, Seven kinds of Configuration Artifact)
- [**3.38**](06-configuration.md#the-required-configuration-basis) CA-GTMACC is required where access to external buyers needs governance. (Configuration, The required configuration basis)

</details>

See also: [Configuration Artifact](#g-configuration-artifact), [Unit Type](#g-unit-type), [external Node](#g-external-node), [Node Lifecycle Stage](#g-node-lifecycle-stage)

### <a id="g-ca-offtax"></a>CA-OFFTAX

*Also: Offering Taxonomy Types*

The Configuration Artifact, also called Offering Taxonomy Types, that configures the organization's classifications of Offerings: its Offering Taxonomy Types.

<details>
<summary>Statements 3.5, 8.11, 3.1</summary>

- [**3.5**](06-configuration.md#seven-kinds-of-configuration-artifact) Offering Taxonomy Types (CA-OFFTAX) configures the organization's classifications of Offerings, the catalog items it makes available. (Configuration, Seven kinds of Configuration Artifact)
- [**8.11**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Taxonomy Type is an organization's classification of Offerings. (Offerings & Composition, How Offerings are classified)
- [**3.1**](06-configuration.md#seven-kinds-of-configuration-artifact) O2A defines seven kinds of Configuration Artifact. (Configuration, Seven kinds of Configuration Artifact)

</details>

See also: [Configuration Artifact](#g-configuration-artifact), [Offering](#g-offering), [Offering Taxonomy Type](#g-offering-taxonomy-type)

### <a id="g-ca-plmgmt"></a>CA-PLMGMT

*Also: P&L Management*

The Configuration Artifact, also called P&L Management, that configures how the organization governs profit and loss by Unit Type and Node Lifecycle Stage.

<details>
<summary>Statements 3.6, 3.1</summary>

- [**3.6**](06-configuration.md#seven-kinds-of-configuration-artifact) P&L Management (CA-PLMGMT) configures how the organization governs profit and loss by Unit Type and Node Lifecycle Stage. (Configuration, Seven kinds of Configuration Artifact)
- [**3.1**](06-configuration.md#seven-kinds-of-configuration-artifact) O2A defines seven kinds of Configuration Artifact. (Configuration, Seven kinds of Configuration Artifact)

</details>

See also: [Configuration Artifact](#g-configuration-artifact), [Unit Type](#g-unit-type), [Node Lifecycle Stage](#g-node-lifecycle-stage), [P&L objective](#g-p-and-l-objective)

### <a id="g-ca-shrsvc"></a>CA-SHRSVC

*Also: Shared Services*

The Configuration Artifact, also called Shared Services, that configures payment parameter defaults for services shared within the organization. Its defaults are optional, and it never selects a payment model implicitly.

<details>
<summary>Statements 3.7, 10.15, 3.1</summary>

- [**3.7**](06-configuration.md#seven-kinds-of-configuration-artifact) Shared Services (CA-SHRSVC) configures payment parameter defaults for services shared within the organization. (Configuration, Seven kinds of Configuration Artifact)
- [**10.15**](08-offerings-and-composition.md#how-a-shared-service-is-charged) CA-SHRSVC supplies optional parameter defaults; it never selects a payment model implicitly. (Offerings & Composition, How a shared service is charged)
- [**3.1**](06-configuration.md#seven-kinds-of-configuration-artifact) O2A defines seven kinds of Configuration Artifact. (Configuration, Seven kinds of Configuration Artifact)

</details>

See also: [Configuration Artifact](#g-configuration-artifact), [shared-service Offering](#g-shared-service-offering), [payment model](#g-payment-model)

### <a id="g-ca-unilif"></a>CA-UNILIF

*Also: Unit Lifecycle*

The Configuration Artifact, also called Unit Lifecycle, that configures Node Lifecycle Stages for each Unit Type.

<details>
<summary>Statements 3.3, 3.21, 3.1</summary>

- [**3.3**](06-configuration.md#seven-kinds-of-configuration-artifact) Unit Lifecycle (CA-UNILIF) configures Node Lifecycle Stages for each Unit Type: the stages an organization uses to describe its Nodes. (Configuration, Seven kinds of Configuration Artifact)
- [**3.21**](06-configuration.md#authoring-the-unit-lifecycle) CA-UNILIF configures Node Lifecycle Stages per Unit Type. (Configuration, Authoring the Unit Lifecycle)
- [**3.1**](06-configuration.md#seven-kinds-of-configuration-artifact) O2A defines seven kinds of Configuration Artifact. (Configuration, Seven kinds of Configuration Artifact)

</details>

See also: [Configuration Artifact](#g-configuration-artifact), [Node Lifecycle Stage](#g-node-lifecycle-stage), [Unit Type](#g-unit-type), [effective CA-UNILIF basis](#g-effective-ca-unilif-basis)

### <a id="g-ca-unityp"></a>CA-UNITYP

*Also: Unit Types and Hierarchy*

The Configuration Artifact, also called Unit Types and Hierarchy, that configures the Unit Types and their hierarchy permissions.

<details>
<summary>Statements 3.2, 3.1</summary>

- [**3.2**](06-configuration.md#seven-kinds-of-configuration-artifact) Unit Types and Hierarchy (CA-UNITYP) configures the Unit Types and their hierarchy permissions. (Configuration, Seven kinds of Configuration Artifact)
- [**3.1**](06-configuration.md#seven-kinds-of-configuration-artifact) O2A defines seven kinds of Configuration Artifact. (Configuration, Seven kinds of Configuration Artifact)

</details>

See also: [Configuration Artifact](#g-configuration-artifact), [Unit Type](#g-unit-type), [hierarchy permission](#g-hierarchy-permission)

### <a id="g-cap-table"></a>Cap Table

A Cap Table records the equity structure of an internal Node. Every internal Node has exactly one Cap Table from creation; an external Node has no Cap Table of its own.

<details>
<summary>Statements 20.1, 20.2</summary>

- [**20.1**](10-payments-equity-and-results.md#what-a-cap-table-records) A Cap Table records the equity structure of an internal Node. (Payments, equity and results, What a Cap Table records)
- [**20.2**](10-payments-equity-and-results.md#what-a-cap-table-records) Every internal Node has exactly one Cap Table from creation; an external Node has no Cap Table of its own. Each Cap Table identifies the Node whose equity it records. (Payments, equity and results, What a Cap Table records)

</details>

See also: [internal Node](#g-internal-node), [external Node](#g-external-node), [equity](#g-equity), [Cap Table holder](#g-cap-table-holder)

### <a id="g-cap-table-allocation"></a>Cap Table allocation

The allocation of an internal Node's equity that a Contract sets. An Investment sets one for an existing internal Node when it becomes Signed. A Joint Venture sets one among its constructors for its contract node, as that Node's first Cap Table.

<details>
<summary>Statements 16.1, 16.6, 15.14, 15.16, 20.1</summary>

- [**16.1**](09-contracts.md#what-an-investment-is) An Investment is a Contract that sets an existing internal Node's Cap Table allocation and may schedule capital payments to that Node. (Contracts, What an Investment is)
- [**16.6**](09-contracts.md#equity-set-by-an-investment) An Investment sets an explicit resulting Cap Table allocation when it becomes Signed. (Contracts, Equity set by an Investment)
- [**15.14**](09-contracts.md#constructors-and-their-two-allocations) A Joint Venture carries two allocations among its constructors: a Cap Table allocation for its contract node and a revenue allocation. (Contracts, Constructors and their two allocations)
- [**15.16**](09-contracts.md#constructors-and-their-two-allocations) The first Cap Table of a contract node is the Cap Table allocation of its Joint Venture. Every holder of that first Cap Table is a constructor. (Contracts, Constructors and their two allocations)
- [**20.1**](10-payments-equity-and-results.md#what-a-cap-table-records) A Cap Table records the equity structure of an internal Node. (Payments, equity and results, What a Cap Table records)

</details>

See also: [Cap Table](#g-cap-table), [Investment](#g-investment), [investee](#g-investee), [Joint Venture](#g-joint-venture), [contract node](#g-contract-node), [constructor](#g-constructor)

### <a id="g-cap-table-holder"></a>Cap Table holder

*Also: holder, equity holder*

A Node or an individual person that holds equity recorded on a Cap Table. An outside legal entity uses an external Node.

<details>
<summary>Statements 20.3, 20.1, 6.1</summary>

- [**20.3**](10-payments-equity-and-results.md#what-a-cap-table-records) Cap Table holders may be Nodes or individual persons; a Person holder is not a Node, while an outside legal entity uses an external Node. (Payments, equity and results, What a Cap Table records)
- [**20.1**](10-payments-equity-and-results.md#what-a-cap-table-records) A Cap Table records the equity structure of an internal Node. (Payments, equity and results, What a Cap Table records)
- [**6.1**](07-nodes.md#the-roles-of-an-external-node) An external Node may act as a Contract party, Purchase buyer, seller of its external Offerings, investor, holder of another Node’s equity, Revenue Split destination, lender or borrower. (Nodes, The roles of an external Node)

</details>

See also: [Cap Table](#g-cap-table), [Node](#g-node), [Person holder](#g-person-holder), [external Node](#g-external-node)

### <a id="g-capex"></a>CAPEX

*Also: capital expenditure*

Capital expenditure. An internal Node can mark as CAPEX a cost it records directly or reads as the buyer of a Purchase; the cost stays a Fixed Cost, Offering COGS or General COGS.

- **CAPEX mark**: The mark that says a cost is CAPEX. It can state the number of years over which the marked cost is depreciated. Each payment under a Purchase records the CAPEX mark that applies when it is made, and a later change to the Purchase does not rewrite it. ([17.19](10-payments-equity-and-results.md#recording-and-passing-a-cost), [17.20](10-payments-equity-and-results.md#recording-and-passing-a-cost), [18.7](10-payments-equity-and-results.md#payments-under-a-purchase))

<details>
<summary>Statements 17.18, 17.19, 17.14</summary>

- [**17.18**](10-payments-equity-and-results.md#recording-and-passing-a-cost) CAPEX means capital expenditure. (Payments, equity and results, Recording and passing a cost)
- [**17.19**](10-payments-equity-and-results.md#recording-and-passing-a-cost) An internal Node can mark as CAPEX a cost it records directly or the cost it reads as the buyer of a Purchase. (Payments, equity and results, Recording and passing a cost)
- [**17.14**](10-payments-equity-and-results.md#three-kinds-of-cost) A cost marked as CAPEX stays a Fixed Cost, Offering COGS or General COGS. (Payments, equity and results, Three kinds of cost)

</details>

See also: [depreciation](#g-depreciation), [implementation](#g-implementation), [Fixed Cost](#g-fixed-cost), [Offering COGS](#g-offering-cogs), [General COGS](#g-general-cogs), [cost reading](#g-cost-reading), [Purchase](#g-purchase), [internal Node](#g-internal-node)

### <a id="g-change-parameters"></a>Change Parameters

The Milestone effect by which a Milestone of an Investment starts a scheduled bounded recurring stream, or a Milestone of a Revenue Split changes future allocation parameters.

<details>
<summary>Statements 16.21, 16.20, 16.22, 16.17</summary>

- [**16.21**](09-contracts.md#the-effects-of-a-milestone) A Milestone of an Investment can release a scheduled lump sum (Move Cash), start a scheduled bounded recurring stream (Change Parameters) or move equity (Move Equity). (Contracts, The effects of a Milestone)
- [**16.20**](09-contracts.md#the-effects-of-a-milestone) A Milestone can carry effects, which take place when it is accepted. O2A defines three effects: Move Cash, Change Parameters and Move Equity. (Contracts, The effects of a Milestone)
- [**16.22**](09-contracts.md#the-effects-of-a-milestone) Revenue Split Milestones may change future allocation parameters only; they never change Joint Venture equity or rewrite prior routing. (Contracts, The effects of a Milestone)
- [**16.17**](09-contracts.md#releasing-a-disbursement) Acceptance of a Milestone releases once each disbursement tied to it: a lump sum is paid and a stream starts. A Milestone releases only what its Investment schedules. (Contracts, Releasing a disbursement)

</details>

See also: [Milestone effect](#g-milestone-effect), [Milestone](#g-milestone), [Investment](#g-investment), [Revenue Split](#g-revenue-split), [bounded recurring stream](#g-bounded-recurring-stream)

### <a id="g-cogs"></a>COGS

*Also: cost of goods sold*

Cost of goods sold. O2A distinguishes Offering COGS from General COGS.

<details>
<summary>Statement 17.9</summary>

- [**17.9**](10-payments-equity-and-results.md#three-kinds-of-cost) COGS means cost of goods sold. O2A distinguishes Offering COGS from General COGS. (Payments, equity and results, Three kinds of cost)

</details>

See also: [Offering COGS](#g-offering-cogs), [General COGS](#g-general-cogs), [total COGS](#g-total-cogs)

### <a id="g-collection-point"></a>collection point

A Wallet used as a revenue entry point. A collection point is a Node default Wallet or an Offering Wallet.

<details>
<summary>Statements 14.1, 14.3</summary>

- [**14.1**](09-contracts.md#what-a-revenue-split-is) A collection point is a Wallet used as a revenue entry point. (Contracts, What a Revenue Split is)
- [**14.3**](09-contracts.md#what-a-revenue-split-is) Collection points are a Node default Wallet or an Offering Wallet. (Contracts, What a Revenue Split is)

</details>

See also: [Wallet](#g-wallet), [default Wallet](#g-default-wallet), [Offering Wallet](#g-offering-wallet), [Revenue Split](#g-revenue-split)

### <a id="g-complements"></a>Complements

A Relation type of the commercial plane. It points from an Offering to another Offering that it makes more useful when a buyer has both. By itself it creates no Bundle, and it never enters composed cost.

<details>
<summary>Statements 11.19, 11.4, 11.51</summary>

- [**11.19**](08-offerings-and-composition.md#relations-outside-the-structural-plane) Complements belongs to the commercial plane: it points from an Offering to another Offering that it makes more useful when a buyer has both. By itself it creates no Bundle. (Offerings & Composition, Relations outside the structural plane)
- [**11.4**](08-offerings-and-composition.md#what-a-relation-is) O2A defines exactly eight Relation types: Depends On, Composes Into, Instance Of, Aggregates, Substitutable, Complements, Replaces and Addresses. (Offerings & Composition, What a Relation is)
- [**11.51**](08-offerings-and-composition.md#how-composed-cost-is-calculated) A Depends On Relation in the prerequisite sense, an Aggregates Relation and every Relation outside the structural plane never enter composed cost. (Offerings & Composition, How composed cost is calculated)

</details>

See also: [Relation type](#g-relation-type), [plane](#g-plane), [Offering](#g-offering), [Bundle](#g-bundle), [composed cost](#g-composed-cost)

### <a id="g-component"></a>component

*Also: component Offering*

In composed cost, the components of an Offering are the Offerings it depends on in the encapsulated sense, Offerings that compose into it and its platform. A Bundle's components are the Offerings composing into it.

<details>
<summary>Statements 11.48, 11.8, 11.37, 11.44</summary>

- [**11.48**](08-offerings-and-composition.md#how-composed-cost-is-calculated) Composed cost counts three kinds of component of an Offering: an Offering it depends on in the encapsulated sense, an Offering that composes into it, and the platform of which it is an instance. (Offerings & Composition, How composed cost is calculated)
- [**11.8**](08-offerings-and-composition.md#the-structural-plane) A Composes Into Relation points from a component Offering to the Bundle it belongs to. (Offerings & Composition, The structural plane)
- [**11.37**](08-offerings-and-composition.md#selling-a-bundle-and-dividing-revenue) A Bundle sells its components together at one price and collects the revenue. (Offerings & Composition, Selling a Bundle and dividing revenue)
- [**11.44**](08-offerings-and-composition.md#changes-in-a-bundles-components) A component leaves a Bundle when its Composes Into Relation to the Bundle ends. From that day the Bundle's Revenue Split stops routing to that component. (Offerings & Composition, Changes in a Bundle's components)

</details>

See also: [composed cost](#g-composed-cost), [Composes Into](#g-composes-into), [Bundle](#g-bundle), [encapsulated dependency](#g-encapsulated-dependency), [platform](#g-platform)

### <a id="g-composed-cost"></a>composed cost

The cost of an Offering calculated from applicable Relations, published component Billable Interfaces and supplied inputs. It adds direct components only: Offerings it depends on in the encapsulated sense, Offerings composing into it, its platform.

<details>
<summary>Statements 11.47, 11.48, 11.50</summary>

- [**11.47**](08-offerings-and-composition.md#how-composed-cost-is-calculated) Composed cost is calculated from the applicable Relations, published component Billable Interfaces and supplied inputs. (Offerings & Composition, How composed cost is calculated)
- [**11.48**](08-offerings-and-composition.md#how-composed-cost-is-calculated) Composed cost counts three kinds of component of an Offering: an Offering it depends on in the encapsulated sense, an Offering that composes into it, and the platform of which it is an instance. (Offerings & Composition, How composed cost is calculated)
- [**11.50**](08-offerings-and-composition.md#how-composed-cost-is-calculated) Composed cost adds the direct components only: the published price of a component already includes its own dependencies. (Offerings & Composition, How composed cost is calculated)

</details>

See also: [Offering](#g-offering), [Relation](#g-relation), [Billable Interface](#g-billable-interface), [encapsulated dependency](#g-encapsulated-dependency), [Composes Into](#g-composes-into), [Instance Of](#g-instance-of), [platform](#g-platform), [multiplicity](#g-multiplicity), [realized cost](#g-realized-cost), [component](#g-component)

### <a id="g-composes-into"></a>Composes Into

A structural-plane Relation type. Each such Relation points from a component Offering to the Bundle it belongs to.

<details>
<summary>Statements 11.8, 11.6, 11.4</summary>

- [**11.8**](08-offerings-and-composition.md#the-structural-plane) A Composes Into Relation points from a component Offering to the Bundle it belongs to. (Offerings & Composition, The structural plane)
- [**11.6**](08-offerings-and-composition.md#the-structural-plane) Depends On, Composes Into, Instance Of and Aggregates belong to the structural plane. (Offerings & Composition, The structural plane)
- [**11.4**](08-offerings-and-composition.md#what-a-relation-is) O2A defines exactly eight Relation types: Depends On, Composes Into, Instance Of, Aggregates, Substitutable, Complements, Replaces and Addresses. (Offerings & Composition, What a Relation is)

</details>

See also: [Relation type](#g-relation-type), [component](#g-component), [Bundle](#g-bundle), [plane](#g-plane), [composed cost](#g-composed-cost)

### <a id="g-configuration"></a>Configuration

Configuration is the process by which an organization tailors O2A to its structure.

<details>
<summary>Statement 2.1</summary>

- [**2.1**](05-language-configuration-implementation.md#what-configuration-is) Configuration is the process by which an organization tailors O2A to its structure. (Language, configuration, implementation, What configuration is)

</details>

See also: [O2A](#g-o2a), [organization](#g-organization), [Configuration Artifact](#g-configuration-artifact)

### <a id="g-configuration-artifact"></a>Configuration Artifact

A Configuration Artifact holds an organization's configuration for a defined area, under the configuration governance rules. O2A defines seven kinds of Configuration Artifact.

<details>
<summary>Statements 2.2, 3.1</summary>

- [**2.2**](05-language-configuration-implementation.md#what-configuration-is) A Configuration Artifact holds an organization's configuration for a defined area, under the configuration governance rules. (Language, configuration, implementation, What configuration is)
- [**3.1**](06-configuration.md#seven-kinds-of-configuration-artifact) O2A defines seven kinds of Configuration Artifact. (Configuration, Seven kinds of Configuration Artifact)

</details>

See also: [Configuration](#g-configuration), [organization](#g-organization), [O2A](#g-o2a), [configuration governance state](#g-configuration-governance-state)

### <a id="g-configuration-governance-state"></a>configuration governance state

The state of a Configuration Artifact. The set is exactly Draft, Validated and Iterated.

<details>
<summary>Statements 3.9, 3.11, 3.12, 3.13</summary>

- [**3.9**](06-configuration.md#states-of-a-configuration-artifact) The configuration governance state set is exactly Draft, Validated and Iterated. (Configuration, States of a Configuration Artifact)
- [**3.11**](06-configuration.md#states-of-a-configuration-artifact) A Draft artifact exists as authored configuration but does not unlock dependent areas. (Configuration, States of a Configuration Artifact)
- [**3.12**](06-configuration.md#states-of-a-configuration-artifact) A Validated artifact has been confirmed and actively governs behavior. (Configuration, States of a Configuration Artifact)
- [**3.13**](06-configuration.md#states-of-a-configuration-artifact) An Iterated artifact has been refined at least once after validation and governs behavior as a Validated artifact does. (Configuration, States of a Configuration Artifact)

</details>

See also: [Configuration Artifact](#g-configuration-artifact), [Draft](#g-draft), [Validated](#g-validated), [Iterated](#g-iterated)

### <a id="g-connection"></a>connection

*Also: admitted connection*

What an Offering Taxonomy Type declares its Offerings admit: a Relation type, and optionally the Offering Taxonomy Type at the other end, the sense of a Depends On Relation and whether it is required.

<details>
<summary>Statements 11.22, 11.24</summary>

- [**11.22**](08-offerings-and-composition.md#connections-in-the-offering-taxonomy) An Offering Taxonomy Type can declare the connections its Offerings admit. Each declaration names a Relation type; it may also name the Offering Taxonomy Type at the other end, the sense of a Depends On Relation and whether the connection is required. (Offerings & Composition, Connections in the Offering taxonomy)
- [**11.24**](08-offerings-and-composition.md#connections-in-the-offering-taxonomy) The declarations are defaults and constraints for a kind of Offering; the Relations of each Offering state the facts. (Offerings & Composition, Connections in the Offering taxonomy)

</details>

See also: [Offering Taxonomy Type](#g-offering-taxonomy-type), [Relation type](#g-relation-type), [Depends On](#g-depends-on), [sense](#g-sense)

### <a id="g-constructor"></a>constructor

One of the parties of a Joint Venture among whom it carries its Cap Table allocation and its revenue allocation. Every holder of the first Cap Table of its contract node is a constructor.

<details>
<summary>Statements 15.13, 15.14, 15.16</summary>

- [**15.13**](09-contracts.md#constructors-and-their-two-allocations) Every constructor of a Joint Venture is one of its parties. (Contracts, Constructors and their two allocations)
- [**15.14**](09-contracts.md#constructors-and-their-two-allocations) A Joint Venture carries two allocations among its constructors: a Cap Table allocation for its contract node and a revenue allocation. (Contracts, Constructors and their two allocations)
- [**15.16**](09-contracts.md#constructors-and-their-two-allocations) The first Cap Table of a contract node is the Cap Table allocation of its Joint Venture. Every holder of that first Cap Table is a constructor. (Contracts, Constructors and their two allocations)

</details>

See also: [Joint Venture](#g-joint-venture), [Contract party](#g-contract-party), [Cap Table allocation](#g-cap-table-allocation), [contract node](#g-contract-node)

### <a id="g-consuming-node"></a>consuming Node

The Node that uses the shared-service Offering.

<details>
<summary>Statement 10.6</summary>

- [**10.6**](08-offerings-and-composition.md#what-a-shared-service-offering-is) The consuming Node is the Node that uses the shared-service Offering. (Offerings & Composition, What a shared-service Offering is)

</details>

See also: [Node](#g-node), [shared-service Offering](#g-shared-service-offering)

### <a id="g-container"></a>Container

A Node archetype whose Nodes can contain child Nodes in the operating hierarchy; a child is not required at creation. It is the only archetype that limits its Nodes: they cannot own an Offering.

<details>
<summary>Statements 5.21, 5.22, 5.23, 5.24, 5.15</summary>

- [**5.21**](07-nodes.md#the-container-archetype) A Container Node can contain child Nodes in the operating hierarchy; it does not require a child at creation. (Nodes, The Container archetype)
- [**5.22**](07-nodes.md#the-container-archetype) Container is a Node archetype; Parent describes a relationship between Nodes. (Nodes, The Container archetype)
- [**5.23**](07-nodes.md#the-container-archetype) Container is the only Node archetype that limits what its Nodes may do: it limits the ownership of Offerings. (Nodes, The Container archetype)
- [**5.24**](07-nodes.md#the-container-archetype) A Container Node cannot own an Offering. (Nodes, The Container archetype)
- [**5.15**](07-nodes.md#the-five-node-archetypes) The allowed node archetypes are Core, Supporting, Generic, Container and Unspecified. (Nodes, The five Node archetypes)

</details>

See also: [Node archetype](#g-node-archetype), [operating hierarchy](#g-operating-hierarchy), [Offering](#g-offering), [Parent](#g-parent), [Unit Type](#g-unit-type)

### <a id="g-contract"></a>Contract

A Contract is a formal agreement between at least two distinct party Nodes. O2A recognizes exactly these Contract types: Purchase, Revenue Split and Investment.

<details>
<summary>Statements 12.1, 12.2, 12.5</summary>

- [**12.1**](09-contracts.md#what-a-contract-is) A Contract is a formal agreement between at least two party Nodes. (Contracts, What a Contract is)
- [**12.2**](09-contracts.md#what-a-contract-is) O2A recognizes exactly these Contract types: Purchase, Revenue Split and Investment. (Contracts, What a Contract is)
- [**12.5**](09-contracts.md#what-a-contract-is) Contract parties identify at least two distinct Nodes; two roles held by one Node do not satisfy that requirement. (Contracts, What a Contract is)

</details>

See also: [Contract party](#g-contract-party), [Contract type](#g-contract-type), [Purchase](#g-purchase), [Revenue Split](#g-revenue-split), [Investment](#g-investment), [lifecycle state](#g-lifecycle-state)

### <a id="g-contract-node"></a>contract node

The Node that a Joint Venture creates at Contract signature. It is an internal Node like any other, with its own identity, default Wallet and Cap Table.

<details>
<summary>Statements 14.12, 15.1</summary>

- [**14.12**](09-contracts.md#the-three-revenue-split-variants) Only the Joint Venture variant of Revenue Split creates a Node at Contract signature; this Node is called a contract node. (Contracts, The three Revenue Split variants)
- [**15.1**](09-contracts.md#what-a-contract-node-is) A contract node is an internal Node like any other, with its own identity, default Wallet and Cap Table. (Contracts, What a contract node is)

</details>

See also: [Joint Venture](#g-joint-venture), [internal Node](#g-internal-node), [default Wallet](#g-default-wallet), [Cap Table](#g-cap-table)

### <a id="g-contract-party"></a>Contract party

*Also: party Node, party*

A Node that is a party to a Contract. A Contract has at least two distinct party Nodes, and a party may be an external Node.

<details>
<summary>Statements 12.1, 12.5, 12.4</summary>

- [**12.1**](09-contracts.md#what-a-contract-is) A Contract is a formal agreement between at least two party Nodes. (Contracts, What a Contract is)
- [**12.5**](09-contracts.md#what-a-contract-is) Contract parties identify at least two distinct Nodes; two roles held by one Node do not satisfy that requirement. (Contracts, What a Contract is)
- [**12.4**](09-contracts.md#what-a-contract-is) A Contract party may be an external Node. (Contracts, What a Contract is)

</details>

See also: [Contract](#g-contract), [Node](#g-node), [external Node](#g-external-node)

### <a id="g-contract-terms"></a>Contract terms

The terms of a Contract, which contain the agreement itself. They remain distinct from Interface terms.

<details>
<summary>Statement 12.3</summary>

- [**12.3**](09-contracts.md#what-a-contract-is) Contract terms contain the agreement itself and remain distinct from Interface terms. (Contracts, What a Contract is)

</details>

See also: [Contract](#g-contract), [Interface terms](#g-interface-terms)

### <a id="g-contract-type"></a>Contract type

A kind of Contract. O2A recognizes exactly three Contract types: Purchase, Revenue Split and Investment.

<details>
<summary>Statement 12.2</summary>

- [**12.2**](09-contracts.md#what-a-contract-is) O2A recognizes exactly these Contract types: Purchase, Revenue Split and Investment. (Contracts, What a Contract is)

</details>

See also: [Contract](#g-contract), [Purchase](#g-purchase), [Revenue Split](#g-revenue-split), [Investment](#g-investment)

### <a id="g-core"></a>Core

A Node archetype that describes revenue-generating Unit Types with differentiated value and P&L responsibility.

<details>
<summary>Statements 5.16, 5.15</summary>

- [**5.16**](07-nodes.md#the-five-node-archetypes) The Core Node archetype describes revenue-generating Unit Types with differentiated value and P&L responsibility. (Nodes, The five Node archetypes)
- [**5.15**](07-nodes.md#the-five-node-archetypes) The allowed node archetypes are Core, Supporting, Generic, Container and Unspecified. (Nodes, The five Node archetypes)

</details>

See also: [Node archetype](#g-node-archetype), [Unit Type](#g-unit-type), [P&L](#g-p-and-l)

### <a id="g-cost-based"></a>Cost based

The family of business equations in which the buyer pays for the provider cost. Its equation is Cost pass through.

<details>
<summary>Statements 9.30, 9.17</summary>

- [**9.30**](08-offerings-and-composition.md#the-cost-based-family-and-markup) In the Cost based family the buyer pays for the provider cost; its equation is Cost pass through. (Offerings & Composition, The Cost based family and markup)
- [**9.17**](08-offerings-and-composition.md#fourteen-equations-in-six-families) O2A defines exactly fourteen business equations, in six families. A family says what the buyer pays for. (Offerings & Composition, Fourteen equations in six families)

</details>

See also: [family](#g-family), [business equation](#g-business-equation), [buyer](#g-buyer), [Cost pass through](#g-cost-pass-through)

### <a id="g-cost-pass-through"></a>Cost pass through

The business equation of the Cost based family. It charges the provider cost plus the agreed markup.

<details>
<summary>Statements 9.32, 9.30</summary>

- [**9.32**](08-offerings-and-composition.md#the-cost-based-family-and-markup) Cost pass through charges the provider cost plus the agreed markup. (Offerings & Composition, The Cost based family and markup)
- [**9.30**](08-offerings-and-composition.md#the-cost-based-family-and-markup) In the Cost based family the buyer pays for the provider cost; its equation is Cost pass through. (Offerings & Composition, The Cost based family and markup)

</details>

See also: [Cost based](#g-cost-based), [markup](#g-markup), [business equation](#g-business-equation)

### <a id="g-cost-reading"></a>cost reading

How a buyer reads the cost of a payment under a Purchase, or how the internal payer of a manual sale reads it: as a Fixed Cost, as Offering COGS or as General COGS.

- **Fixed Cost reading**: The cost is read as a Fixed Cost. In a Purchase it may name one Offering of the buyer. It applies when a Purchase states no reading; a manual sale has no default. ([18.3](10-payments-equity-and-results.md#payments-under-a-purchase), [18.4](10-payments-equity-and-results.md#payments-under-a-purchase), [18.18](10-payments-equity-and-results.md#a-manual-sale))
- **Offering COGS reading**: The cost is read as Offering COGS. In a Purchase it names exactly one Offering of the buyer. ([18.3](10-payments-equity-and-results.md#payments-under-a-purchase), [18.4](10-payments-equity-and-results.md#payments-under-a-purchase), [18.5](10-payments-equity-and-results.md#payments-under-a-purchase))
- **General COGS reading**: The cost is read as General COGS. In a Purchase it names no Offering. ([18.3](10-payments-equity-and-results.md#payments-under-a-purchase), [18.4](10-payments-equity-and-results.md#payments-under-a-purchase))

<details>
<summary>Statements 18.3, 18.18, 18.6</summary>

- [**18.3**](10-payments-equity-and-results.md#payments-under-a-purchase) A Purchase can state how its buyer reads the cost: as a Fixed Cost, as Offering COGS or as General COGS. Without a statement the cost is a Fixed Cost. (Payments, equity and results, Payments under a Purchase)
- [**18.18**](10-payments-equity-and-results.md#a-manual-sale) A manual sale paid by an internal Node records the payer's cost reading as a Fixed Cost, Offering COGS or General COGS; no default applies. (Payments, equity and results, A manual sale)
- [**18.6**](10-payments-equity-and-results.md#payments-under-a-purchase) Each payment under a Purchase records the cost reading that applies when it is made; a later change to the Purchase does not rewrite that reading. (Payments, equity and results, Payments under a Purchase)

</details>

See also: [Purchase](#g-purchase), [Fixed Cost](#g-fixed-cost), [Offering COGS](#g-offering-cogs), [General COGS](#g-general-cogs), [manual sale](#g-manual-sale)

### <a id="g-customer-type"></a>Customer type

*Also: customer-segment type, customer segment*

A customer segment configured in CA-CUSNED. A Customer type classifies an external Node by saying which customer segment it belongs to.

<details>
<summary>Statements 3.29, 3.4, 6.4, 6.7</summary>

- [**3.29**](06-configuration.md#customer-types-and-needs) A Customer type is a customer segment configured in CA-CUSNED. (Configuration, Customer types and Needs)
- [**3.4**](06-configuration.md#seven-kinds-of-configuration-artifact) Customers and Needs (CA-CUSNED) is the Configuration Artifact that defines an organization's customer-segment types and need categories. (Configuration, Seven kinds of Configuration Artifact)
- [**6.4**](07-nodes.md#customer-type-of-an-external-node) An external Node can name one Customer type from the organization's configuration. The Customer type says which customer segment the external Node belongs to. (Nodes, Customer type of an external Node)
- [**6.7**](07-nodes.md#customer-type-of-an-external-node) A Customer type classifies an external Node and neither adds nor removes any of its roles. (Nodes, Customer type of an external Node)

</details>

See also: [CA-CUSNED](#g-ca-cusned), [external Node](#g-external-node), [Need](#g-need)

## D

### <a id="g-data-product"></a>Data product

An Offering Archetype that permits the business equations Flat subscription, Per seat, Unit based and Plan. Its suggested default is Flat subscription.

<details>
<summary>Statements 9.66, 8.15</summary>

- [**9.66**](08-offerings-and-composition.md#what-each-offering-archetype-permits) Data product permits Flat subscription, Per seat, Unit based and Plan. Its suggested default is Flat subscription. (Offerings & Composition, What each Offering Archetype permits)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [Offering Archetype](#g-offering-archetype), [business equation](#g-business-equation), [Flat subscription](#g-flat-subscription), [Per seat](#g-per-seat), [Unit based](#g-unit-based)

### <a id="g-default-equation"></a>default equation

*Also: default business equation, Offering Taxonomy Type default*

The one business equation an Offering Taxonomy Type chooses within its admissible set. An ordinary Offering starts with the default equation of its Offering Taxonomy Type.

<details>
<summary>Statements 9.55, 9.56</summary>

- [**9.55**](08-offerings-and-composition.md#the-equation-of-an-offering) An Offering Taxonomy Type chooses one default business equation within its admissible set. (Offerings & Composition, The equation of an Offering)
- [**9.56**](08-offerings-and-composition.md#the-equation-of-an-offering) An ordinary Offering starts with its Offering Taxonomy Type's default equation. (Offerings & Composition, The equation of an Offering)

</details>

See also: [Offering Taxonomy Type](#g-offering-taxonomy-type), [business equation](#g-business-equation), [ordinary Offering](#g-ordinary-offering)

### <a id="g-default-wallet"></a>default Wallet

*Also: Node default Wallet*

The Wallet every internal Node has, exactly one per Node. It is one of the two kinds of collection point.

<details>
<summary>Statements 17.4, 14.3</summary>

- [**17.4**](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) Every internal Node has exactly one default Wallet; every Offering except an external Offering has exactly one matching Offering Wallet. (Payments, equity and results, Wallets and the unit of account)
- [**14.3**](09-contracts.md#what-a-revenue-split-is) Collection points are a Node default Wallet or an Offering Wallet. (Contracts, What a Revenue Split is)

</details>

See also: [Wallet](#g-wallet), [internal Node](#g-internal-node), [collection point](#g-collection-point), [Offering Wallet](#g-offering-wallet)

### <a id="g-depends-on"></a>Depends On

*Also: dependency*

The Relation type that points from an Offering to an Offering it depends on. It belongs to the structural plane and has one of two senses: encapsulated or prerequisite.

<details>
<summary>Statements 11.7, 11.12, 11.6</summary>

- [**11.7**](08-offerings-and-composition.md#the-structural-plane) A Depends On Relation points from an Offering to an Offering it depends on. (Offerings & Composition, The structural plane)
- [**11.12**](08-offerings-and-composition.md#two-senses-of-depends-on) A Depends On Relation has one of two senses: encapsulated or prerequisite. (Offerings & Composition, Two senses of Depends On)
- [**11.6**](08-offerings-and-composition.md#the-structural-plane) Depends On, Composes Into, Instance Of and Aggregates belong to the structural plane. (Offerings & Composition, The structural plane)

</details>

See also: [Relation type](#g-relation-type), [sense](#g-sense), [encapsulated dependency](#g-encapsulated-dependency), [prerequisite dependency](#g-prerequisite-dependency)

### <a id="g-depreciation"></a>depreciation

When an implementation depreciates a cost marked as CAPEX, a P&L reads only the parts that fall in its period; the parts add up to the whole cost. O2A defines no way to depreciate it.

<details>
<summary>Statements 17.22, 17.20, 17.21</summary>

- [**17.22**](10-payments-equity-and-results.md#recording-and-passing-a-cost) When an implementation depreciates a cost marked as CAPEX, a P&L reads only the parts that fall in its period, and the parts add up to the whole cost. (Payments, equity and results, Recording and passing a cost)
- [**17.20**](10-payments-equity-and-results.md#recording-and-passing-a-cost) A CAPEX mark can state the number of years over which the marked cost is depreciated. (Payments, equity and results, Recording and passing a cost)
- [**17.21**](10-payments-equity-and-results.md#recording-and-passing-a-cost) O2A defines no way to depreciate a cost marked as CAPEX; an implementation can set one. (Payments, equity and results, Recording and passing a cost)

</details>

See also: [CAPEX](#g-capex), [implementation](#g-implementation), [P&L](#g-p-and-l)

### <a id="g-derived-value"></a>derived value

A value that a formula computes from source data. Every value is authored, recorded or derived.

<details>
<summary>Statements 2.7, 2.4</summary>

- [**2.7**](05-language-configuration-implementation.md#authored-recorded-and-derived-values) A formula computes a derived value from source data. (Language, configuration, implementation, Authored, recorded and derived values)
- [**2.4**](05-language-configuration-implementation.md#authored-recorded-and-derived-values) Every value is authored, recorded or derived. (Language, configuration, implementation, Authored, recorded and derived values)

</details>

See also: [authored value](#g-authored-value), [recorded value](#g-recorded-value), [P&L](#g-p-and-l)

### <a id="g-destination"></a>destination

*Also: Revenue Split destination*

Where a Revenue Split routes inbound revenue. Each destination is either an external Node or a collection point of an internal Node.

<details>
<summary>Statement 14.2</summary>

- [**14.2**](09-contracts.md#what-a-revenue-split-is) A Revenue Split routes inbound revenue from its source collection points to its destinations. Each destination is either an external Node or a collection point of an internal Node. (Contracts, What a Revenue Split is)

</details>

See also: [Revenue Split](#g-revenue-split), [external Node](#g-external-node), [collection point](#g-collection-point), [internal Node](#g-internal-node)

### <a id="g-direct-transfer"></a>Direct Transfer

Classifies capital or another Node transfer without P&L effect, including Investment disbursements and Joint Venture payouts of retained revenue. It changes Wallet balances and never appears in a P&L.

<details>
<summary>Statements 18.19, 18.20</summary>

- [**18.19**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) Direct Transfer classifies capital or another Node transfer without P&L effect, including Investment disbursements and Joint Venture payouts of retained revenue. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.20**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A Direct Transfer changes Wallet balances and never appears in a P&L. (Payments, equity and results, Direct Transfers outside the P&L)

</details>

See also: [P&L](#g-p-and-l), [Investment](#g-investment), [Joint Venture](#g-joint-venture), [Wallet](#g-wallet), [loan](#g-loan), [Revenue Split](#g-revenue-split)

### <a id="g-disbursement"></a>disbursement

*Also: capital payment*

A capital payment that an Investment schedules from one or more of its investors to the investee: a lump sum or a bounded recurring stream.

- **lump sum**: One of the two forms of a disbursement: it is released once, and on release it is paid. ([16.11](09-contracts.md#disbursements-and-recurring-streams), [16.16](09-contracts.md#releasing-a-disbursement), [16.17](09-contracts.md#releasing-a-disbursement), [16.21](09-contracts.md#the-effects-of-a-milestone))

<details>
<summary>Statements 16.11, 16.1</summary>

- [**16.11**](09-contracts.md#disbursements-and-recurring-streams) A disbursement is a capital payment that an Investment schedules from one or more of its investors to the investee: a lump sum or a bounded recurring stream. (Contracts, Disbursements and recurring streams)
- [**16.1**](09-contracts.md#what-an-investment-is) An Investment is a Contract that sets an existing internal Node's Cap Table allocation and may schedule capital payments to that Node. (Contracts, What an Investment is)

</details>

See also: [Investment](#g-investment), [investor](#g-investor), [investee](#g-investee), [bounded recurring stream](#g-bounded-recurring-stream)

### <a id="g-draft"></a>Draft

A state of Configuration Artifacts, Offerings and Contracts. Draft configuration is being defined and unlocks no dependent area. Offerings are created in Draft. A Draft Contract has its terms in preparation and no effect.

<details>
<summary>Statements 3.10, 3.11, 10.24, 12.7, 3.9, 10.23</summary>

- [**3.10**](06-configuration.md#states-of-a-configuration-artifact) In Draft, configuration rules and structure are being defined. (Configuration, States of a Configuration Artifact)
- [**3.11**](06-configuration.md#states-of-a-configuration-artifact) A Draft artifact exists as authored configuration but does not unlock dependent areas. (Configuration, States of a Configuration Artifact)
- [**10.24**](08-offerings-and-composition.md#the-life-of-an-offering) An Offering is created in Draft. (Offerings & Composition, The life of an Offering)
- [**12.7**](09-contracts.md#the-states-of-a-contract) Draft means the terms are being prepared and the Contract has no effect. (Contracts, The states of a Contract)
- [**3.9**](06-configuration.md#states-of-a-configuration-artifact) The configuration governance state set is exactly Draft, Validated and Iterated. (Configuration, States of a Configuration Artifact)
- [**10.23**](08-offerings-and-composition.md#the-life-of-an-offering) Offering states are Draft, Active, Deprecated and Retired. (Offerings & Composition, The life of an Offering)

</details>

See also: [configuration governance state](#g-configuration-governance-state), [Configuration Artifact](#g-configuration-artifact), [Offering state](#g-offering-state), [Contract](#g-contract), [lifecycle state](#g-lifecycle-state), [Active](#g-active)

## E

### <a id="g-effective-ca-unilif-basis"></a>effective CA-UNILIF basis

The CA-UNILIF basis, explicit or implicit, that CA-PLMGMT and CA-GTMACC depend on. When CA-UNILIF is omitted, one supplied implicit stage, after the Validated Unit Type prerequisite, counts as Validated for unlocking them.

<details>
<summary>Statements 3.18, 3.20, 3.24, 3.25, 3.23</summary>

- [**3.18**](06-configuration.md#the-order-of-configuration) CA-PLMGMT depends on the effective CA-UNILIF basis, explicit or implicit. (Configuration, The order of configuration)
- [**3.20**](06-configuration.md#the-order-of-configuration) CA-GTMACC depends on CA-CUSNED, CA-UNITYP and the effective CA-UNILIF basis. (Configuration, The order of configuration)
- [**3.24**](06-configuration.md#authoring-the-unit-lifecycle) An omitted CA-UNILIF uses one supplied implicit stage after the Validated Unit Type prerequisite. (Configuration, Authoring the Unit Lifecycle)
- [**3.25**](06-configuration.md#authoring-the-unit-lifecycle) That permitted implicit basis counts as the effective Validated CA-UNILIF state for unlocking CA-PLMGMT and CA-GTMACC. (Configuration, Authoring the Unit Lifecycle)
- [**3.23**](06-configuration.md#authoring-the-unit-lifecycle) Explicit authoring of CA-UNILIF is optional. (Configuration, Authoring the Unit Lifecycle)

</details>

See also: [CA-UNILIF](#g-ca-unilif), [CA-PLMGMT](#g-ca-plmgmt), [CA-GTMACC](#g-ca-gtmacc), [Validated](#g-validated)

### <a id="g-enabling-platform"></a>Enabling platform

An Offering Archetype that permits the business equations Per seat, Two part tariff, Parametric subscription, Plan and Unit based. Its suggested default is Per seat.

<details>
<summary>Statements 9.63, 8.15</summary>

- [**9.63**](08-offerings-and-composition.md#what-each-offering-archetype-permits) Enabling platform permits Per seat, Two part tariff, Parametric subscription, Plan and Unit based. Its suggested default is Per seat. (Offerings & Composition, What each Offering Archetype permits)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [Offering Archetype](#g-offering-archetype), [business equation](#g-business-equation), [Per seat](#g-per-seat), [Two part tariff](#g-two-part-tariff), [Parametric subscription](#g-parametric-subscription)

### <a id="g-encapsulated-dependency"></a>encapsulated dependency

A Depends On Relation in the encapsulated sense, invisible to the buyer and priced inside the dependent Offering: the price of the Offering depended on is a cost of the dependent Offering.

<details>
<summary>Statements 11.13, 11.12</summary>

- [**11.13**](08-offerings-and-composition.md#two-senses-of-depends-on) An encapsulated dependency is invisible to the buyer and priced inside the dependent Offering: the price of the Offering it depends on is a cost of the dependent Offering. (Offerings & Composition, Two senses of Depends On)
- [**11.12**](08-offerings-and-composition.md#two-senses-of-depends-on) A Depends On Relation has one of two senses: encapsulated or prerequisite. (Offerings & Composition, Two senses of Depends On)

</details>

See also: [Depends On](#g-depends-on), [sense](#g-sense), [buyer](#g-buyer), [Offering](#g-offering), [composed cost](#g-composed-cost)

### <a id="g-equal-split"></a>Equal split

An allocation method that gives the same share of the general pool to each Offering that takes part in the allocation.

<details>
<summary>Statements 19.16, 19.11</summary>

- [**19.16**](10-payments-equity-and-results.md#the-four-allocation-methods) Equal split gives the same share of the general pool to each Offering that takes part in the allocation. (Payments, equity and results, The four allocation methods)
- [**19.11**](10-payments-equity-and-results.md#dividing-the-general-pool) O2A defines four allocation methods: Proportional to revenue, Equal split, Proportional to headcount and Weighted. (Payments, equity and results, Dividing the general pool)

</details>

See also: [allocation method](#g-allocation-method), [general pool](#g-general-pool), [Offering](#g-offering)

### <a id="g-equity"></a>equity

The equity of an internal Node is recorded on its Cap Table, among holders that are Nodes or individual persons, in basis points that total exactly 10,000. It is independent of revenue allocation and operating hierarchy.

<details>
<summary>Statements 20.1, 20.2, 20.3, 20.5, 20.11</summary>

- [**20.1**](10-payments-equity-and-results.md#what-a-cap-table-records) A Cap Table records the equity structure of an internal Node. (Payments, equity and results, What a Cap Table records)
- [**20.2**](10-payments-equity-and-results.md#what-a-cap-table-records) Every internal Node has exactly one Cap Table from creation; an external Node has no Cap Table of its own. Each Cap Table identifies the Node whose equity it records. (Payments, equity and results, What a Cap Table records)
- [**20.3**](10-payments-equity-and-results.md#what-a-cap-table-records) Cap Table holders may be Nodes or individual persons; a Person holder is not a Node, while an outside legal entity uses an external Node. (Payments, equity and results, What a Cap Table records)
- [**20.5**](10-payments-equity-and-results.md#what-a-cap-table-records) A Cap Table totals exactly 10,000 basis points, while Revenue Split destinations total at most 10,000. (Payments, equity and results, What a Cap Table records)
- [**20.11**](10-payments-equity-and-results.md#how-a-cap-table-changes) Equity is independent of revenue allocation and operating hierarchy; an equity change moves no cash and contributes no P&L revenue, cost or margin. (Payments, equity and results, How a Cap Table changes)

</details>

See also: [Cap Table](#g-cap-table), [basis point](#g-basis-point), [revenue allocation](#g-revenue-allocation), [operating hierarchy](#g-operating-hierarchy)

### <a id="g-excluded-payment"></a>excluded payment

A payment that the selection rule of a Revenue Split excludes. It has not been allocated and remains whole at the source collection point.

<details>
<summary>Statements 14.23, 14.25</summary>

- [**14.23**](09-contracts.md#selecting-revenue-for-a-split) A payment that the selection rule excludes remains whole at the source collection point. (Contracts, Selecting revenue for a split)
- [**14.25**](09-contracts.md#selecting-revenue-for-a-split) An excluded payment has not been allocated; an unallocated residual is the amount left after allocating a selected payment. (Contracts, Selecting revenue for a split)

</details>

See also: [payment](#g-payment), [selection rule](#g-selection-rule), [Revenue Split](#g-revenue-split), [collection point](#g-collection-point)

### <a id="g-external-buyer"></a>external buyer

An external Node that buys through a Purchase. It must name its Customer type.

<details>
<summary>Statements 6.1, 6.5, 13.2</summary>

- [**6.1**](07-nodes.md#the-roles-of-an-external-node) An external Node may act as a Contract party, Purchase buyer, seller of its external Offerings, investor, holder of another Node’s equity, Revenue Split destination, lender or borrower. (Nodes, The roles of an external Node)
- [**6.5**](07-nodes.md#customer-type-of-an-external-node) An external Node that buys through a Purchase must name its Customer type. (Nodes, Customer type of an external Node)
- [**13.2**](09-contracts.md#what-a-purchase-is) A buyer is the Node that buys an Offering through a Purchase. (Contracts, What a Purchase is)

</details>

See also: [buyer](#g-buyer), [external Node](#g-external-node), [Purchase](#g-purchase), [Customer type](#g-customer-type), [CA-GTMACC](#g-ca-gtmacc)

### <a id="g-external-node"></a>external Node

An external Node represents a party outside the Root organization and stays outside its operating hierarchy.

<details>
<summary>Statement 4.13</summary>

- [**4.13**](07-nodes.md#nodes-outside-the-organization) An external Node represents a party outside the Root organization and stays outside its operating hierarchy. (Nodes, Nodes outside the organization)

</details>

See also: [Node](#g-node), [Root](#g-root), [operating hierarchy](#g-operating-hierarchy), [organization](#g-organization)

### <a id="g-external-offering"></a>external Offering

Something an external Node provides to the organization. It belongs to that external Node.

<details>
<summary>Statement 8.6</summary>

- [**8.6**](08-offerings-and-composition.md#kinds-of-offering-and-their-owners) An external Offering is something an external Node provides to the organization. It belongs to that external Node. (Offerings & Composition, Kinds of Offering and their owners)

</details>

See also: [external Node](#g-external-node), [Offering](#g-offering), [organization](#g-organization)

## F

### <a id="g-family"></a>family

A group of business equations that says what the buyer pays for. O2A defines six families for its fourteen business equations; a family does not replace the formulas of its equations.

<details>
<summary>Statements 9.17, 9.18</summary>

- [**9.17**](08-offerings-and-composition.md#fourteen-equations-in-six-families) O2A defines exactly fourteen business equations, in six families. A family says what the buyer pays for. (Offerings & Composition, Fourteen equations in six families)
- [**9.18**](08-offerings-and-composition.md#fourteen-equations-in-six-families) A family groups equations and does not replace their formulas. (Offerings & Composition, Fourteen equations in six families)

</details>

See also: [business equation](#g-business-equation), [buyer](#g-buyer), [O2A](#g-o2a)

### <a id="g-first-allocation"></a>first allocation

The allocation of a Cap Table's equity when its Node is created. For a contract node, it is the Cap Table allocation of its Joint Venture. For another new internal Node other than Root, it can give the equity to the Parent of the Node or to Root, or divide it among several holders.

<details>
<summary>Statements 20.6, 20.8, 20.7, 15.16, 15.8</summary>

- [**20.6**](10-payments-equity-and-results.md#how-a-cap-table-changes) A Cap Table changes in four ways only: its first allocation at the creation of its Node, a direct edit, an Investment, and a Milestone of an Investment that moves equity. (Payments, equity and results, How a Cap Table changes)
- [**20.8**](10-payments-equity-and-results.md#how-a-cap-table-changes) That first allocation can give the equity to the Parent of the Node or to Root, or divide it among several holders. (Payments, equity and results, How a Cap Table changes)
- [**20.7**](10-payments-equity-and-results.md#how-a-cap-table-changes) A new internal Node other than Root or a contract node holds all of its own equity, unless its first allocation states otherwise. (Payments, equity and results, How a Cap Table changes)
- [**15.16**](09-contracts.md#constructors-and-their-two-allocations) The first Cap Table of a contract node is the Cap Table allocation of its Joint Venture. Every holder of that first Cap Table is a constructor. (Contracts, Constructors and their two allocations)
- [**15.8**](09-contracts.md#creating-the-contract-node) In one act, a Joint Venture creates its contract node, the default Wallet and the first Cap Table of that Node, and sets its revenue allocation. (Contracts, Creating the contract node)

</details>

See also: [Cap Table](#g-cap-table), [equity](#g-equity), [Parent](#g-parent), [Root](#g-root), [Cap Table allocation](#g-cap-table-allocation), [contract node](#g-contract-node)

### <a id="g-fixed-allocation"></a>Fixed Allocation

A payment model that charges the shared-service Offering's fixed amount.

<details>
<summary>Statements 10.12, 10.9</summary>

- [**10.12**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Fixed Allocation charges the Offering's fixed amount. (Offerings & Composition, How a shared service is charged)
- [**10.9**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Each shared-service Offering explicitly selects one payment model: Percentage of Revenue, Fixed per Employee or Fixed Allocation. (Offerings & Composition, How a shared service is charged)

</details>

See also: [payment model](#g-payment-model), [shared-service Offering](#g-shared-service-offering)

### <a id="g-fixed-cost"></a>Fixed Cost

Records a real fixed cost of a Node. It can be attributed to one of that Node's own Offerings.

<details>
<summary>Statement 17.12</summary>

- [**17.12**](10-payments-equity-and-results.md#three-kinds-of-cost) Fixed Cost records a real fixed cost of a Node. It can be attributed to one of that Node's own Offerings. (Payments, equity and results, Three kinds of cost)

</details>

See also: [Node](#g-node), [Offering](#g-offering)

### <a id="g-fixed-per-employee"></a>Fixed per Employee

A payment model that multiplies the shared-service Offering's amount per employee by the consuming Node's employee headcount.

<details>
<summary>Statements 10.11, 10.9</summary>

- [**10.11**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Fixed per Employee multiplies the Offering's amount per employee by the consuming Node's employee headcount. (Offerings & Composition, How a shared service is charged)
- [**10.9**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Each shared-service Offering explicitly selects one payment model: Percentage of Revenue, Fixed per Employee or Fixed Allocation. (Offerings & Composition, How a shared service is charged)

</details>

See also: [payment model](#g-payment-model), [shared-service Offering](#g-shared-service-offering), [consuming Node](#g-consuming-node)

### <a id="g-fixed-price-per-scope"></a>Fixed price per scope

A business equation of the Work and delivery family that multiplies each named scope price by the number of accepted scopes and adds the results.

<details>
<summary>Statements 9.35, 9.33</summary>

- [**9.35**](08-offerings-and-composition.md#the-work-and-delivery-family) Fixed price per scope multiplies each named scope price by the number of accepted scopes and adds the results. (Offerings & Composition, The Work and delivery family)
- [**9.33**](08-offerings-and-composition.md#the-work-and-delivery-family) In the Work and delivery family the buyer pays for effort, a scope or an outcome; its equations are Time and materials, Fixed price per scope and Outcome based. (Offerings & Composition, The Work and delivery family)

</details>

See also: [business equation](#g-business-equation), [Work and delivery](#g-work-and-delivery), [accepted scope](#g-accepted-scope)

### <a id="g-flat-subscription"></a>Flat subscription

A business equation of the Access per period family that charges a fixed fee for a billing period, reduced in proportion to the active days for a partial period.

<details>
<summary>Statements 9.24, 9.23</summary>

- [**9.24**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) Flat subscription charges a fixed fee for a billing period, reduced in proportion to the active days for a partial period. (Offerings & Composition, The Access per period and Hybrid families)
- [**9.23**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) In the Access per period family the buyer pays for access over the period; its equations are Flat subscription, Per seat, Plan and Parametric subscription. (Offerings & Composition, The Access per period and Hybrid families)

</details>

See also: [Access per period](#g-access-per-period), [billing period](#g-billing-period), [business equation](#g-business-equation)

## G

### <a id="g-general-cogs"></a>General COGS

A cost of goods sold that a Node records without a target Offering. It goes into the Node's general pool.

<details>
<summary>Statements 17.11, 17.9</summary>

- [**17.11**](10-payments-equity-and-results.md#three-kinds-of-cost) General COGS is a cost of goods sold that a Node records without a target Offering. It goes into the Node’s general pool. (Payments, equity and results, Three kinds of cost)
- [**17.9**](10-payments-equity-and-results.md#three-kinds-of-cost) COGS means cost of goods sold. O2A distinguishes Offering COGS from General COGS. (Payments, equity and results, Three kinds of cost)

</details>

See also: [COGS](#g-cogs), [Node](#g-node), [Offering](#g-offering), [general pool](#g-general-pool)

### <a id="g-general-pool"></a>general pool

The pool of a Node that its General COGS goes into. When a P&L is read, it is divided among the Node's Offerings by the Node's allocation method.

<details>
<summary>Statements 17.11, 19.10</summary>

- [**17.11**](10-payments-equity-and-results.md#three-kinds-of-cost) General COGS is a cost of goods sold that a Node records without a target Offering. It goes into the Node’s general pool. (Payments, equity and results, Three kinds of cost)
- [**19.10**](10-payments-equity-and-results.md#dividing-the-general-pool) When a P&L is read, the general pool is divided among the Node’s Offerings by the Node’s allocation method. (Payments, equity and results, Dividing the general pool)

</details>

See also: [General COGS](#g-general-cogs), [P&L](#g-p-and-l), [allocation method](#g-allocation-method), [Node](#g-node)

### <a id="g-generic"></a>Generic

A Node archetype that describes Unit Types that provide commodity services shared across the organization. It describes Unit Types for analysis and does not limit what their Nodes may do. The words "shared across the organization" recall Shared Service. They do not oblige a Generic Unit Type to provide shared services: each Unit Type states whether its Nodes may provide them.

<details>
<summary>Statements 5.18, 5.15, 5.20, 10.3</summary>

- [**5.18**](07-nodes.md#the-five-node-archetypes) The Generic Node archetype describes Unit Types that provide commodity services shared across the organization. (Nodes, The five Node archetypes)
- [**5.15**](07-nodes.md#the-five-node-archetypes) The allowed node archetypes are Core, Supporting, Generic, Container and Unspecified. (Nodes, The five Node archetypes)
- [**5.20**](07-nodes.md#the-five-node-archetypes) Core, Supporting, Generic and Unspecified describe Unit Types for analysis; none of them limits what the Nodes of a Unit Type may do. (Nodes, The five Node archetypes)
- [**10.3**](08-offerings-and-composition.md#what-a-shared-service-offering-is) Each Unit Type explicitly states whether its Nodes may provide shared services. (Offerings & Composition, What a shared-service Offering is)

</details>

See also: [Node archetype](#g-node-archetype), [organization](#g-organization), [Unit Type](#g-unit-type), [Shared Service](#g-shared-service)

### <a id="g-gross-margin"></a>gross margin

The gross margin of an Offering is its revenue minus its total COGS. For a Node, it is its revenue minus the Offering COGS of its Offerings and the General COGS allocated to them.

<details>
<summary>Statements 19.22, 19.26, 19.2</summary>

- [**19.22**](10-payments-equity-and-results.md#revenue-and-margins-of-an-offering) The gross margin of an Offering is its revenue minus its total COGS. (Payments, equity and results, Revenue and margins of an Offering)
- [**19.26**](10-payments-equity-and-results.md#revenue-and-margins-of-a-node) The gross margin of a Node is its revenue minus the Offering COGS of its Offerings and the General COGS allocated to them. (Payments, equity and results, Revenue and margins of a Node)
- [**19.2**](10-payments-equity-and-results.md#what-a-pl-shows) Revenue, cost totals, gross margin, net margin and margin percentages of a P&L are derived values. (Payments, equity and results, What a P&L shows)

</details>

See also: [revenue](#g-revenue), [total COGS](#g-total-cogs), [Offering COGS](#g-offering-cogs), [General COGS](#g-general-cogs)

## H

### <a id="g-hierarchy-permission"></a>hierarchy permission

What each Unit Type states, in CA-UNITYP, about whether its Nodes may contain children and whether they may have a parent.

<details>
<summary>Statements 3.2, 5.6, 5.7, 5.8, 5.9, 5.10</summary>

- [**3.2**](06-configuration.md#seven-kinds-of-configuration-artifact) Unit Types and Hierarchy (CA-UNITYP) configures the Unit Types and their hierarchy permissions. (Configuration, Seven kinds of Configuration Artifact)
- [**5.6**](07-nodes.md#who-may-be-parent-of-whom) Each Unit Type explicitly states whether its Nodes may contain children. (Nodes, Who may be Parent of whom)
- [**5.7**](07-nodes.md#who-may-be-parent-of-whom) Each Unit Type explicitly states whether its Nodes may have a parent. (Nodes, Who may be Parent of whom)
- [**5.8**](07-nodes.md#who-may-be-parent-of-whom) Creation and parent reassignment require the parent’s Unit Type to permit children. (Nodes, Who may be Parent of whom)
- [**5.9**](07-nodes.md#who-may-be-parent-of-whom) Creation and parent reassignment require the child’s Unit Type to permit a parent. (Nodes, Who may be Parent of whom)
- [**5.10**](07-nodes.md#who-may-be-parent-of-whom) These hierarchy permissions also apply to an implicit Root parent. (Nodes, Who may be Parent of whom)

</details>

See also: [Unit Type](#g-unit-type), [CA-UNITYP](#g-ca-unityp), [Node](#g-node), [Root](#g-root)

### <a id="g-hybrid"></a>Hybrid

The family of business equations in which the buyer pays for access plus each unit. Its equation is Two part tariff.

<details>
<summary>Statements 9.28, 9.17</summary>

- [**9.28**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) In the Hybrid family the buyer pays for access plus each unit; its equation is Two part tariff. (Offerings & Composition, The Access per period and Hybrid families)
- [**9.17**](08-offerings-and-composition.md#fourteen-equations-in-six-families) O2A defines exactly fourteen business equations, in six families. A family says what the buyer pays for. (Offerings & Composition, Fourteen equations in six families)

</details>

See also: [family](#g-family), [business equation](#g-business-equation), [buyer](#g-buyer), [Two part tariff](#g-two-part-tariff)

## I

### <a id="g-implementation"></a>implementation

Used in statements [17.21](10-payments-equity-and-results.md#recording-and-passing-a-cost), [17.22](10-payments-equity-and-results.md#recording-and-passing-a-cost).

See also: [O2A](#g-o2a), [CAPEX](#g-capex), [depreciation](#g-depreciation)

### <a id="g-infrastructure-capacity"></a>Infrastructure capacity

An Offering Archetype that permits Unit based, Tiered usage, Volume usage, Cost pass through and Two part tariff. Its suggested default is Unit based.

<details>
<summary>Statements 9.61, 8.15</summary>

- [**9.61**](08-offerings-and-composition.md#what-each-offering-archetype-permits) Infrastructure capacity permits Unit based, Tiered usage, Volume usage, Cost pass through and Two part tariff. Its suggested default is Unit based. (Offerings & Composition, What each Offering Archetype permits)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [Offering Archetype](#g-offering-archetype), [Unit based](#g-unit-based), [Cost pass through](#g-cost-pass-through), [Two part tariff](#g-two-part-tariff)

### <a id="g-instance-of"></a>Instance Of

A structural-plane Relation type. Each such Relation points from an Offering to the platform Offering of which it is one instance; its multiplicity states among how many instances the platform's cost is divided.

<details>
<summary>Statements 11.9, 11.6, 11.17</summary>

- [**11.9**](08-offerings-and-composition.md#the-structural-plane) An Instance Of Relation points from an Offering to the platform Offering of which it is one instance. Its multiplicity states among how many instances the cost of the platform is divided. (Offerings & Composition, The structural plane)
- [**11.6**](08-offerings-and-composition.md#the-structural-plane) Depends On, Composes Into, Instance Of and Aggregates belong to the structural plane. (Offerings & Composition, The structural plane)
- [**11.17**](08-offerings-and-composition.md#two-senses-of-depends-on) Only a Depends On Relation has a sense, and only an Instance Of Relation has a multiplicity. (Offerings & Composition, Two senses of Depends On)

</details>

See also: [Relation type](#g-relation-type), [platform](#g-platform), [multiplicity](#g-multiplicity), [plane](#g-plane), [composed cost](#g-composed-cost)

### <a id="g-integral-split"></a>integral split

A Revenue Split that covers a whole Node: every collection point of its source Node, present and future, under one allocation.

<details>
<summary>Statements 14.31, 14.30</summary>

- [**14.31**](09-contracts.md#integral-splits-over-a-whole-node) An integral split covers every collection point of its source Node, present and future, under one allocation. (Contracts, Integral splits over a whole Node)
- [**14.30**](09-contracts.md#integral-splits-over-a-whole-node) A Revenue Split covers one source collection point or, as an integral split, a whole Node. (Contracts, Integral splits over a whole Node)

</details>

See also: [Revenue Split](#g-revenue-split), [collection point](#g-collection-point), [Node](#g-node), [Joint Venture](#g-joint-venture)

### <a id="g-interest"></a>interest

A fixed amount that a loan can state: the borrower pays it to the lender on top of the loan's amount. Its payment is recorded as Direct Transfers, which never appear in a P&L.

<details>
<summary>Statements 18.24, 18.26, 18.22, 18.20</summary>

- [**18.24**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A loan can state its interest: a fixed amount that the borrower pays to the lender on top of the amount of the loan. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.26**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) The payment of the interest of a loan is recorded as one or more Direct Transfers from the borrower to the lender; each names the loan whose interest it pays. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.22**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A Direct Transfer that records an amount released by an Investment, a payout of retained revenue, the repayment of a loan or the payment of its interest is never a loan. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.20**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A Direct Transfer changes Wallet balances and never appears in a P&L. (Payments, equity and results, Direct Transfers outside the P&L)

</details>

See also: [loan](#g-loan), [borrower](#g-borrower), [lender](#g-lender), [repayment](#g-repayment), [Direct Transfer](#g-direct-transfer), [P&L](#g-p-and-l)

### <a id="g-interface-terms"></a>Interface terms

The structured commercial values used by the business equation, such as rates, fees and pricing bands. They remain distinct from Contract terms.

<details>
<summary>Statements 9.3, 12.3</summary>

- [**9.3**](08-offerings-and-composition.md#prices-on-a-billable-interface) Interface terms are the structured commercial values used by the business equation, such as rates, fees and pricing bands. (Offerings & Composition, Prices on a Billable Interface)
- [**12.3**](09-contracts.md#what-a-contract-is) Contract terms contain the agreement itself and remain distinct from Interface terms. (Contracts, What a Contract is)

</details>

See also: [business equation](#g-business-equation), [Contract terms](#g-contract-terms), [Billable Interface](#g-billable-interface)

### <a id="g-intermediary"></a>intermediary

The Node that owns the Offering at the target end of an Aggregates Relation.

<details>
<summary>Statements 11.11, 11.10</summary>

- [**11.11**](08-offerings-and-composition.md#the-structural-plane) The Node that owns the Offering at the target end of an Aggregates Relation is an intermediary. (Offerings & Composition, The structural plane)
- [**11.10**](08-offerings-and-composition.md#the-structural-plane) An Aggregates Relation points from a seller Offering to the Offering of an intermediary. (Offerings & Composition, The structural plane)

</details>

See also: [Node](#g-node), [Aggregates](#g-aggregates), [intermediary Offering](#g-intermediary-offering), [take](#g-take)

### <a id="g-intermediary-offering"></a>intermediary Offering

The Offering of an intermediary, at the target end of an Aggregates Relation from a seller Offering.

<details>
<summary>Statements 11.10, 11.11, 9.41</summary>

- [**11.10**](08-offerings-and-composition.md#the-structural-plane) An Aggregates Relation points from a seller Offering to the Offering of an intermediary. (Offerings & Composition, The structural plane)
- [**11.11**](08-offerings-and-composition.md#the-structural-plane) The Node that owns the Offering at the target end of an Aggregates Relation is an intermediary. (Offerings & Composition, The structural plane)
- [**9.41**](08-offerings-and-composition.md#the-intermediation-family-and-referenced-transactions) A referenced transaction requires an Aggregates Relation from the seller Offering to the intermediary Offering that holds when the transaction occurs. (Offerings & Composition, The Intermediation family and referenced transactions)

</details>

See also: [intermediary](#g-intermediary), [Aggregates](#g-aggregates), [seller Offering](#g-seller-offering), [referenced transaction](#g-referenced-transaction)

### <a id="g-intermediation"></a>Intermediation

The family of business equations in which the buyer pays for the settlement of a flow. Its equations are Transaction fee and Percentage take.

<details>
<summary>Statements 9.38, 9.17</summary>

- [**9.38**](08-offerings-and-composition.md#the-intermediation-family-and-referenced-transactions) In the Intermediation family the buyer pays for the settlement of a flow; its equations are Transaction fee and Percentage take. (Offerings & Composition, The Intermediation family and referenced transactions)
- [**9.17**](08-offerings-and-composition.md#fourteen-equations-in-six-families) O2A defines exactly fourteen business equations, in six families. A family says what the buyer pays for. (Offerings & Composition, Fourteen equations in six families)

</details>

See also: [family](#g-family), [business equation](#g-business-equation), [buyer](#g-buyer), [Transaction fee](#g-transaction-fee), [Percentage take](#g-percentage-take)

### <a id="g-internal-node"></a>internal Node

Used in statements [5.2](07-nodes.md#what-a-unit-type-is), [5.13](07-nodes.md#what-a-node-archetype-is), [20.1](10-payments-equity-and-results.md#what-a-cap-table-records), [17.2](10-payments-equity-and-results.md#wallets-and-the-unit-of-account), [20.2](10-payments-equity-and-results.md#what-a-cap-table-records), [14.2](09-contracts.md#what-a-revenue-split-is), [16.1](09-contracts.md#what-an-investment-is), [16.3](09-contracts.md#what-an-investment-is), [18.14](10-payments-equity-and-results.md#a-manual-sale), [7.4](07-nodes.md#the-stage-of-a-node), [5.3](07-nodes.md#what-a-unit-type-is), [6.3](07-nodes.md#the-roles-of-an-external-node).

<details>
<summary>Statement 4.13</summary>

- [**4.13**](07-nodes.md#nodes-outside-the-organization) An external Node represents a party outside the Root organization and stays outside its operating hierarchy. (Nodes, Nodes outside the organization)

</details>

See also: [external Node](#g-external-node), [Node](#g-node), [operating hierarchy](#g-operating-hierarchy)

### <a id="g-investee"></a>investee

The existing internal Node whose Cap Table allocation an Investment sets and to which it may schedule disbursements. It must exist before the Contract is created.

<details>
<summary>Statements 16.3, 16.1, 16.11</summary>

- [**16.3**](09-contracts.md#what-an-investment-is) The investee must be an internal Node that exists before Contract creation. (Contracts, What an Investment is)
- [**16.1**](09-contracts.md#what-an-investment-is) An Investment is a Contract that sets an existing internal Node's Cap Table allocation and may schedule capital payments to that Node. (Contracts, What an Investment is)
- [**16.11**](09-contracts.md#disbursements-and-recurring-streams) A disbursement is a capital payment that an Investment schedules from one or more of its investors to the investee: a lump sum or a bounded recurring stream. (Contracts, Disbursements and recurring streams)

</details>

See also: [Investment](#g-investment), [internal Node](#g-internal-node), [disbursement](#g-disbursement), [Cap Table allocation](#g-cap-table-allocation)

### <a id="g-investment"></a>Investment

A Contract that sets an existing internal Node's Cap Table allocation and may schedule capital payments to that Node. It is one of the three Contract types.

<details>
<summary>Statements 16.1, 12.2</summary>

- [**16.1**](09-contracts.md#what-an-investment-is) An Investment is a Contract that sets an existing internal Node's Cap Table allocation and may schedule capital payments to that Node. (Contracts, What an Investment is)
- [**12.2**](09-contracts.md#what-a-contract-is) O2A recognizes exactly these Contract types: Purchase, Revenue Split and Investment. (Contracts, What a Contract is)

</details>

See also: [Contract](#g-contract), [internal Node](#g-internal-node), [equity](#g-equity), [Cap Table allocation](#g-cap-table-allocation), [disbursement](#g-disbursement), [investor](#g-investor), [investee](#g-investee)

### <a id="g-investor"></a>investor

*Also: investor Node*

A Node of an Investment from which the Investment may schedule disbursements to the investee. Every Investment has one or more investor Nodes.

<details>
<summary>Statements 16.2, 16.11, 16.1</summary>

- [**16.2**](09-contracts.md#what-an-investment-is) An Investment has one or more investor Nodes. (Contracts, What an Investment is)
- [**16.11**](09-contracts.md#disbursements-and-recurring-streams) A disbursement is a capital payment that an Investment schedules from one or more of its investors to the investee: a lump sum or a bounded recurring stream. (Contracts, Disbursements and recurring streams)
- [**16.1**](09-contracts.md#what-an-investment-is) An Investment is a Contract that sets an existing internal Node's Cap Table allocation and may schedule capital payments to that Node. (Contracts, What an Investment is)

</details>

See also: [Investment](#g-investment), [Node](#g-node), [disbursement](#g-disbursement), [investee](#g-investee)

### <a id="g-iterated"></a>Iterated

A configuration governance state: the Configuration Artifact has been refined at least once after validation and governs behavior as a Validated artifact does.

<details>
<summary>Statements 3.13, 3.9</summary>

- [**3.13**](06-configuration.md#states-of-a-configuration-artifact) An Iterated artifact has been refined at least once after validation and governs behavior as a Validated artifact does. (Configuration, States of a Configuration Artifact)
- [**3.9**](06-configuration.md#states-of-a-configuration-artifact) The configuration governance state set is exactly Draft, Validated and Iterated. (Configuration, States of a Configuration Artifact)

</details>

See also: [configuration governance state](#g-configuration-governance-state), [Configuration Artifact](#g-configuration-artifact), [Validated](#g-validated), [Draft](#g-draft)

## J

### <a id="g-joint-venture"></a>Joint Venture

*Also: Joint Venture variant*

The variant of Revenue Split that creates a Node, its contract node, at Contract signature. It carries two allocations among its constructors: a Cap Table allocation for its contract node and a revenue allocation.

- **route on arrival**: The default: the Joint Venture routes its revenue to its constructors when it arrives. ([15.20](09-contracts.md#routing-or-retaining-joint-venture-revenue), [15.19](09-contracts.md#routing-or-retaining-joint-venture-revenue))
- **retain**: The Joint Venture routes nothing and still claims its source. The revenue stays in the Wallets of its contract node, and the revenue allocation only records the agreed shares. ([15.20](09-contracts.md#routing-or-retaining-joint-venture-revenue), [15.21](09-contracts.md#routing-or-retaining-joint-venture-revenue))

<details>
<summary>Statements 14.12, 14.8, 15.14</summary>

- [**14.12**](09-contracts.md#the-three-revenue-split-variants) Only the Joint Venture variant of Revenue Split creates a Node at Contract signature; this Node is called a contract node. (Contracts, The three Revenue Split variants)
- [**14.8**](09-contracts.md#the-three-revenue-split-variants) A Revenue Split has one of three variants: Standalone, Bundle Linked or Joint Venture. (Contracts, The three Revenue Split variants)
- [**15.14**](09-contracts.md#constructors-and-their-two-allocations) A Joint Venture carries two allocations among its constructors: a Cap Table allocation for its contract node and a revenue allocation. (Contracts, Constructors and their two allocations)

</details>

See also: [Revenue Split](#g-revenue-split), [contract node](#g-contract-node), [constructor](#g-constructor), [revenue allocation](#g-revenue-allocation), [Cap Table allocation](#g-cap-table-allocation), [integral split](#g-integral-split)

## L

### <a id="g-lender"></a>lender

The Node that makes a Direct Transfer marked as a loan. The borrower owes it the amount of the loan and pays it any interest. An external Node may act as a lender.

<details>
<summary>Statements 18.21, 18.24, 6.1</summary>

- [**18.21**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A Direct Transfer can be marked as a loan: the Node that receives it, the borrower, then owes its amount to the Node that makes it, the lender. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.24**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A loan can state its interest: a fixed amount that the borrower pays to the lender on top of the amount of the loan. (Payments, equity and results, Direct Transfers outside the P&L)
- [**6.1**](07-nodes.md#the-roles-of-an-external-node) An external Node may act as a Contract party, Purchase buyer, seller of its external Offerings, investor, holder of another Node’s equity, Revenue Split destination, lender or borrower. (Nodes, The roles of an external Node)

</details>

See also: [loan](#g-loan), [borrower](#g-borrower), [interest](#g-interest), [Direct Transfer](#g-direct-transfer), [external Node](#g-external-node)

### <a id="g-lifecycle-state"></a>lifecycle state

The state of a Contract in its lifecycle, which O2A governs. A Purchase follows Draft → Active → Terminated; a Revenue Split and an Investment follow Draft → Signed → Active → Terminated.

<details>
<summary>Statements 12.6, 12.11, 12.13, 12.14</summary>

- [**12.6**](09-contracts.md#the-states-of-a-contract) O2A governs the lifecycle state of a Contract. (Contracts, The states of a Contract)
- [**12.11**](09-contracts.md#the-path-of-a-contract) A Purchase follows Draft → Active → Terminated. (Contracts, The path of a Contract)
- [**12.13**](09-contracts.md#the-path-of-a-contract) A Revenue Split follows Draft → Signed → Active → Terminated. (Contracts, The path of a Contract)
- [**12.14**](09-contracts.md#the-path-of-a-contract) An Investment follows Draft → Signed → Active → Terminated. (Contracts, The path of a Contract)

</details>

See also: [Contract](#g-contract), [Purchase](#g-purchase), [Revenue Split](#g-revenue-split), [Investment](#g-investment)

### <a id="g-loan"></a>loan

A Direct Transfer marked as a loan: the Node that receives it, the borrower, owes its amount to the Node that makes it, the lender. It can state a repayment date and its interest.

<details>
<summary>Statements 18.21, 18.22, 18.23, 18.24</summary>

- [**18.21**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A Direct Transfer can be marked as a loan: the Node that receives it, the borrower, then owes its amount to the Node that makes it, the lender. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.22**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A Direct Transfer that records an amount released by an Investment, a payout of retained revenue, the repayment of a loan or the payment of its interest is never a loan. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.23**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A loan can state a repayment date, the date by which the borrower repays its amount and pays any interest. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.24**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A loan can state its interest: a fixed amount that the borrower pays to the lender on top of the amount of the loan. (Payments, equity and results, Direct Transfers outside the P&L)

</details>

See also: [Direct Transfer](#g-direct-transfer), [lender](#g-lender), [borrower](#g-borrower), [repayment](#g-repayment), [repayment date](#g-repayment-date), [interest](#g-interest)

## M

### <a id="g-managed-service"></a>Managed service

An Offering Archetype that permits Flat subscription, Per seat, Outcome based, Two part tariff and Unit based. Its suggested default is Flat subscription.

<details>
<summary>Statements 9.60, 8.15</summary>

- [**9.60**](08-offerings-and-composition.md#what-each-offering-archetype-permits) Managed service permits Flat subscription, Per seat, Outcome based, Two part tariff and Unit based. Its suggested default is Flat subscription. (Offerings & Composition, What each Offering Archetype permits)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [Offering Archetype](#g-offering-archetype), [Flat subscription](#g-flat-subscription), [Per seat](#g-per-seat), [Two part tariff](#g-two-part-tariff)

### <a id="g-manual-sale"></a>manual sale

A recorded fixed-amount payment that an internal Node receives from another Node, naming no sold Offering and no Contract.

<details>
<summary>Statement 18.14</summary>

- [**18.14**](10-payments-equity-and-results.md#a-manual-sale) A manual sale is a recorded fixed-amount payment that an internal Node receives from another Node, naming no sold Offering and no Contract. (Payments, equity and results, A manual sale)

</details>

See also: [internal Node](#g-internal-node), [Node](#g-node), [Offering](#g-offering), [Contract](#g-contract)

### <a id="g-margin"></a>margin

Gross margin or net margin. A margin is read as an amount and as a percentage of the corresponding revenue; with zero revenue the percentage is undefined.

<details>
<summary>Statements 19.28, 19.31, 19.2</summary>

- [**19.28**](10-payments-equity-and-results.md#revenue-and-margins-of-a-node) A margin is read as an amount and as a percentage of the corresponding revenue. With zero revenue the percentage is undefined. (Payments, equity and results, Revenue and margins of a Node)
- [**19.31**](10-payments-equity-and-results.md#pl-objectives) A P&L objective names one margin, gross or net, and is a percentage of the corresponding revenue. (Payments, equity and results, P&L objectives)
- [**19.2**](10-payments-equity-and-results.md#what-a-pl-shows) Revenue, cost totals, gross margin, net margin and margin percentages of a P&L are derived values. (Payments, equity and results, What a P&L shows)

</details>

See also: [gross margin](#g-gross-margin), [net margin](#g-net-margin), [revenue](#g-revenue), [P&L](#g-p-and-l)

### <a id="g-mark"></a>mark

A mark an Offering can carry to say that it is intended for sale outside the organization. The mark does not make the Offering an external Offering or its owner an external Node.

<details>
<summary>Statements 8.9, 8.10</summary>

- [**8.9**](08-offerings-and-composition.md#kinds-of-offering-and-their-owners) An Offering can carry a mark that it is intended for sale outside the organization. (Offerings & Composition, Kinds of Offering and their owners)
- [**8.10**](08-offerings-and-composition.md#kinds-of-offering-and-their-owners) The mark does not make the Offering an external Offering or its owner an external Node. (Offerings & Composition, Kinds of Offering and their owners)

</details>

See also: [Offering](#g-offering), [organization](#g-organization), [external Offering](#g-external-offering), [external Node](#g-external-node)

### <a id="g-markup"></a>markup

A percentage of the cost it applies to. The marked-up cost is that cost plus that percentage of it.

<details>
<summary>Statement 9.31</summary>

- [**9.31**](08-offerings-and-composition.md#the-cost-based-family-and-markup) A markup is a percentage of the cost it applies to: the marked-up cost is that cost plus that percentage of it. (Offerings & Composition, The Cost based family and markup)

</details>

See also: [Time and materials](#g-time-and-materials), [Cost pass through](#g-cost-pass-through)

### <a id="g-measurement"></a>Measurement

A recorded value from an Oracle.

<details>
<summary>Statement 9.10</summary>

- [**9.10**](08-offerings-and-composition.md#service-levels-and-measurements) A Measurement is a recorded value from an Oracle. (Offerings & Composition, Service levels and Measurements)

</details>

See also: [Oracle](#g-oracle), [recorded value](#g-recorded-value)

### <a id="g-metered-usage"></a>Metered usage

The family of business equations in which the buyer pays for each unit. Its equations are Unit based, Tiered usage and Volume usage.

<details>
<summary>Statement 9.19</summary>

- [**9.19**](08-offerings-and-composition.md#the-metered-usage-family) In the Metered usage family the buyer pays for each unit; its equations are Unit based, Tiered usage and Volume usage. (Offerings & Composition, The Metered usage family)

</details>

See also: [family](#g-family), [Unit based](#g-unit-based), [Tiered usage](#g-tiered-usage), [Volume usage](#g-volume-usage)

### <a id="g-milestone"></a>Milestone

A Milestone describes the condition that guarantees its acceptance. A Contract can have Milestones; each Milestone belongs to exactly one Contract and has an identifier unique within that Contract.

<details>
<summary>Statements 12.20, 12.19, 12.21</summary>

- [**12.20**](09-contracts.md#milestones-and-their-acceptance) A Milestone describes the condition that guarantees its acceptance. (Contracts, Milestones and their acceptance)
- [**12.19**](09-contracts.md#milestones-and-their-acceptance) A Contract can have Milestones. (Contracts, Milestones and their acceptance)
- [**12.21**](09-contracts.md#milestones-and-their-acceptance) Every Milestone belongs to exactly one Contract and has an identifier unique within that Contract. (Contracts, Milestones and their acceptance)

</details>

See also: [Contract](#g-contract), [acceptance](#g-acceptance), [Pending](#g-pending), [Reached](#g-reached), [Milestone effect](#g-milestone-effect)

### <a id="g-milestone-effect"></a>Milestone effect

Something a Milestone can carry that takes place when the Milestone is accepted, and only while its Contract is Active. O2A defines three effects: Move Cash, Change Parameters and Move Equity.

<details>
<summary>Statements 16.20, 16.24, 16.21</summary>

- [**16.20**](09-contracts.md#the-effects-of-a-milestone) A Milestone can carry effects, which take place when it is accepted. O2A defines three effects: Move Cash, Change Parameters and Move Equity. (Contracts, The effects of a Milestone)
- [**16.24**](09-contracts.md#the-effects-of-a-milestone) Milestone effects take place only while the Contract is Active. (Contracts, The effects of a Milestone)
- [**16.21**](09-contracts.md#the-effects-of-a-milestone) A Milestone of an Investment can release a scheduled lump sum (Move Cash), start a scheduled bounded recurring stream (Change Parameters) or move equity (Move Equity). (Contracts, The effects of a Milestone)

</details>

See also: [Milestone](#g-milestone), [Move Cash](#g-move-cash), [Change Parameters](#g-change-parameters), [Move Equity](#g-move-equity)

### <a id="g-minimally-required-configuration-basis"></a>minimally required configuration basis

The Configuration Artifacts CA-CUSNED, CA-UNITYP, CA-OFFTAX and CA-PLMGMT. An organization is operational only when each of them is Validated or Iterated.

<details>
<summary>Statements 3.34, 3.35</summary>

- [**3.34**](06-configuration.md#the-required-configuration-basis) CA-CUSNED, CA-UNITYP, CA-OFFTAX and CA-PLMGMT form the minimally required configuration basis. (Configuration, The required configuration basis)
- [**3.35**](06-configuration.md#the-required-configuration-basis) An organization is operational only when each artifact of its minimally required configuration basis is Validated or Iterated. (Configuration, The required configuration basis)

</details>

See also: [CA-CUSNED](#g-ca-cusned), [CA-UNITYP](#g-ca-unityp), [CA-OFFTAX](#g-ca-offtax), [CA-PLMGMT](#g-ca-plmgmt), [operational](#g-operational), [Configuration Artifact](#g-configuration-artifact)

### <a id="g-move-cash"></a>Move Cash

The Milestone effect by which a Milestone of an Investment releases a scheduled lump sum.

<details>
<summary>Statements 16.21, 16.20, 16.17</summary>

- [**16.21**](09-contracts.md#the-effects-of-a-milestone) A Milestone of an Investment can release a scheduled lump sum (Move Cash), start a scheduled bounded recurring stream (Change Parameters) or move equity (Move Equity). (Contracts, The effects of a Milestone)
- [**16.20**](09-contracts.md#the-effects-of-a-milestone) A Milestone can carry effects, which take place when it is accepted. O2A defines three effects: Move Cash, Change Parameters and Move Equity. (Contracts, The effects of a Milestone)
- [**16.17**](09-contracts.md#releasing-a-disbursement) Acceptance of a Milestone releases once each disbursement tied to it: a lump sum is paid and a stream starts. A Milestone releases only what its Investment schedules. (Contracts, Releasing a disbursement)

</details>

See also: [Milestone effect](#g-milestone-effect), [Milestone](#g-milestone), [Investment](#g-investment), [disbursement](#g-disbursement)

### <a id="g-move-equity"></a>Move Equity

The Milestone effect by which a Milestone of an Investment moves equity from holder to holder among the existing holders, the investors and the investee of that Investment.

<details>
<summary>Statements 16.21, 20.13, 16.20</summary>

- [**16.21**](09-contracts.md#the-effects-of-a-milestone) A Milestone of an Investment can release a scheduled lump sum (Move Cash), start a scheduled bounded recurring stream (Change Parameters) or move equity (Move Equity). (Contracts, The effects of a Milestone)
- [**20.13**](10-payments-equity-and-results.md#equity-under-an-active-investment) A Milestone that moves equity moves it from holder to holder among the existing holders, the investors and the investee of its Investment. (Payments, equity and results, Equity under an Active Investment)
- [**16.20**](09-contracts.md#the-effects-of-a-milestone) A Milestone can carry effects, which take place when it is accepted. O2A defines three effects: Move Cash, Change Parameters and Move Equity. (Contracts, The effects of a Milestone)

</details>

See also: [Milestone effect](#g-milestone-effect), [Milestone](#g-milestone), [Investment](#g-investment), [equity](#g-equity)

### <a id="g-multiplicity"></a>multiplicity

In an Instance Of Relation, the number of instances among which the cost of the platform is divided. Only an Instance Of Relation has a multiplicity.

<details>
<summary>Statements 11.9, 11.17, 11.49</summary>

- [**11.9**](08-offerings-and-composition.md#the-structural-plane) An Instance Of Relation points from an Offering to the platform Offering of which it is one instance. Its multiplicity states among how many instances the cost of the platform is divided. (Offerings & Composition, The structural plane)
- [**11.17**](08-offerings-and-composition.md#two-senses-of-depends-on) Only a Depends On Relation has a sense, and only an Instance Of Relation has a multiplicity. (Offerings & Composition, Two senses of Depends On)
- [**11.49**](08-offerings-and-composition.md#how-composed-cost-is-calculated) Each component contributes the amount that its own published Billable Interface gives for the period with the inputs supplied for it; a platform contributes that amount divided by the multiplicity. (Offerings & Composition, How composed cost is calculated)

</details>

See also: [Instance Of](#g-instance-of), [platform](#g-platform), [composed cost](#g-composed-cost)

## N

### <a id="g-need"></a>Need

*Also: Need category, need category*

A Need category configured in CA-CUSNED. Needs describe what the organization aims to address. Need category is another name for a Need.

<details>
<summary>Statements 3.30, 3.4, 3.28</summary>

- [**3.30**](06-configuration.md#customer-types-and-needs) A Need is a Need category configured in CA-CUSNED. Need category is another name for a Need. (Configuration, Customer types and Needs)
- [**3.4**](06-configuration.md#seven-kinds-of-configuration-artifact) Customers and Needs (CA-CUSNED) is the Configuration Artifact that defines an organization's customer-segment types and need categories. (Configuration, Seven kinds of Configuration Artifact)
- [**3.28**](06-configuration.md#customer-types-and-needs) Customer types and Needs describe whom the organization aims to serve and what it aims to address. (Configuration, Customer types and Needs)

</details>

See also: [CA-CUSNED](#g-ca-cusned), [Customer type](#g-customer-type), [Addresses](#g-addresses), [Need coverage](#g-need-coverage)

### <a id="g-need-coverage"></a>Need coverage

*Also: coverage*

A derived reading of Addresses Relations and Need categories in CA-CUSNED, binary for each Need at time t: at least one addressing Offering, or none. Its result lists every current organization Need, including uncovered ones.

<details>
<summary>Statements 11.56, 11.58, 11.59, 11.57</summary>

- [**11.56**](08-offerings-and-composition.md#need-coverage) Coverage is a derived reading of Addresses Relations and Need categories in CA-CUSNED. (Offerings & Composition, Need coverage)
- [**11.58**](08-offerings-and-composition.md#need-coverage) Coverage is binary for each Need: at least one addressing Offering at t, or none. (Offerings & Composition, Need coverage)
- [**11.59**](08-offerings-and-composition.md#need-coverage) A coverage result lists every current organization Need, including all uncovered Needs. (Offerings & Composition, Need coverage)
- [**11.57**](08-offerings-and-composition.md#need-coverage) Coverage requires the governing Need categories, historical Addresses Relations and the reading time t. (Offerings & Composition, Need coverage)

</details>

See also: [Need](#g-need), [Addresses](#g-addresses), [CA-CUSNED](#g-ca-cusned), [Offering](#g-offering)

### <a id="g-net-margin"></a>net margin

The net margin of an Offering is its gross margin minus the Fixed Costs attributed to it. For a Node, it is its gross margin minus its Fixed Costs, including those attributed to its Offerings.

<details>
<summary>Statements 19.23, 19.27, 19.2</summary>

- [**19.23**](10-payments-equity-and-results.md#revenue-and-margins-of-an-offering) The net margin of an Offering is its gross margin minus the Fixed Costs attributed to it. (Payments, equity and results, Revenue and margins of an Offering)
- [**19.27**](10-payments-equity-and-results.md#revenue-and-margins-of-a-node) The net margin of a Node is its gross margin minus its Fixed Costs, including those attributed to its Offerings. (Payments, equity and results, Revenue and margins of a Node)
- [**19.2**](10-payments-equity-and-results.md#what-a-pl-shows) Revenue, cost totals, gross margin, net margin and margin percentages of a P&L are derived values. (Payments, equity and results, What a P&L shows)

</details>

See also: [gross margin](#g-gross-margin), [Fixed Cost](#g-fixed-cost), [Offering](#g-offering), [Node](#g-node)

### <a id="g-net-revenue"></a>net revenue

The revenue an Offering or Node reads after the amounts a Revenue Split routes away from the Wallet on which that revenue arrived, shared revenue included. It is the same reading as its revenue.

<details>
<summary>Statements 19.4, 19.20, 19.24</summary>

- [**19.4**](10-payments-equity-and-results.md#routed-revenue-in-a-pl) Revenue that a Revenue Split routes away reduces the revenue of the Offering or Node on whose Wallet it arrived; that Offering or Node reads its net revenue, after the routed amounts. (Payments, equity and results, Routed revenue in a P&L)
- [**19.20**](10-payments-equity-and-results.md#revenue-and-margins-of-an-offering) The revenue of an Offering is the revenue of its sales, less what Revenue Splits route away from its Offering Wallet, plus the shared revenue routed to its Offering Wallet. (Payments, equity and results, Revenue and margins of an Offering)
- [**19.24**](10-payments-equity-and-results.md#revenue-and-margins-of-a-node) The revenue of a Node is the revenue of its Offerings, plus its revenue that belongs to no Offering, plus the shared revenue routed to its default Wallet. (Payments, equity and results, Revenue and margins of a Node)

</details>

See also: [revenue](#g-revenue), [shared revenue](#g-shared-revenue), [Revenue Split](#g-revenue-split), [Offering](#g-offering), [Node](#g-node), [Wallet](#g-wallet)

### <a id="g-node"></a>Node

A Node is an organizational unit. It can represent a team, department, business unit, subsidiary, shared vehicle or another discrete organizational group.

<details>
<summary>Statements 4.1, 4.2</summary>

- [**4.1**](07-nodes.md#what-a-node-is) A Node denotes an organizational unit. (Nodes, What a Node is)
- [**4.2**](07-nodes.md#what-a-node-is) A Node can represent a team, department, business unit, subsidiary, shared vehicle or another discrete organizational group. (Nodes, What a Node is)

</details>

See also: [Unit Type](#g-unit-type), [external Node](#g-external-node), [Root](#g-root)

### <a id="g-node-archetype"></a>Node archetype

*Also: node archetype*

A Node archetype is a category defined by O2A that describes the general role of a Node. Each Unit Type selects exactly one: Core, Supporting, Generic, Container or Unspecified.

<details>
<summary>Statements 5.11, 5.15, 5.12</summary>

- [**5.11**](07-nodes.md#what-a-node-archetype-is) A Node archetype is a category defined by O2A that describes the general role of a Node. (Nodes, What a Node archetype is)
- [**5.15**](07-nodes.md#the-five-node-archetypes) The allowed node archetypes are Core, Supporting, Generic, Container and Unspecified. (Nodes, The five Node archetypes)
- [**5.12**](07-nodes.md#what-a-node-archetype-is) Each Unit Type selects exactly one Node archetype. (Nodes, What a Node archetype is)

</details>

See also: [Node](#g-node), [Unit Type](#g-unit-type), [Core](#g-core), [Supporting](#g-supporting), [Generic](#g-generic), [Container](#g-container), [Unspecified](#g-unspecified)

### <a id="g-node-lifecycle-stage"></a>Node Lifecycle Stage

A stage an organization uses to describe its Nodes. CA-UNILIF configures the Node Lifecycle Stages for each Unit Type.

<details>
<summary>Statements 3.3, 3.21, 7.5</summary>

- [**3.3**](06-configuration.md#seven-kinds-of-configuration-artifact) Unit Lifecycle (CA-UNILIF) configures Node Lifecycle Stages for each Unit Type: the stages an organization uses to describe its Nodes. (Configuration, Seven kinds of Configuration Artifact)
- [**3.21**](06-configuration.md#authoring-the-unit-lifecycle) CA-UNILIF configures Node Lifecycle Stages per Unit Type. (Configuration, Authoring the Unit Lifecycle)
- [**7.5**](07-nodes.md#the-stage-of-a-node) Each supplied Node Lifecycle Stage must belong to that Node's Unit Type. (Nodes, The stage of a Node)

</details>

See also: [CA-UNILIF](#g-ca-unilif), [Node](#g-node), [Unit Type](#g-unit-type)

## O

### <a id="g-o2a"></a>O2A

*Also: Open Organization Alliance*

O2A means Open Organization Alliance. It is a semantic standard for organizational structure, offerings, agreements and value flows.

<details>
<summary>Statements 1.1, 1.2</summary>

- [**1.1**](03-what-is-o2a.md#what-o2a-covers-and-leaves-open) O2A means Open Organization Alliance. (What is O2A, What O2A covers and leaves open)
- [**1.2**](03-what-is-o2a.md#what-o2a-covers-and-leaves-open) O2A is a semantic standard for organizational structure, offerings, agreements and value flows. (What is O2A, What O2A covers and leaves open)

</details>

### <a id="g-offering"></a>Offering

*Also: catalog item*

Something a Node provides: a catalog item that can be bought, subscribed to or used.

<details>
<summary>Statements 8.1, 3.5</summary>

- [**8.1**](08-offerings-and-composition.md#what-an-offering-is) An Offering is something a Node provides: a catalog item that can be bought, subscribed to or used. (Offerings & Composition, What an Offering is)
- [**3.5**](06-configuration.md#seven-kinds-of-configuration-artifact) Offering Taxonomy Types (CA-OFFTAX) configures the organization's classifications of Offerings, the catalog items it makes available. (Configuration, Seven kinds of Configuration Artifact)

</details>

See also: [Node](#g-node)

### <a id="g-offering-archetype"></a>Offering Archetype

An optional O2A classification that defines the permitted business equations and may suggest commercial defaults: a suggested default equation, Offering Units and SLA metrics.

<details>
<summary>Statements 8.14, 8.15</summary>

- [**8.14**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype is an optional O2A classification that defines the permitted business equations and may suggest commercial defaults. (Offerings & Composition, How Offerings are classified)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [O2A](#g-o2a), [business equation](#g-business-equation), [Offering Unit](#g-offering-unit), [SLA](#g-sla), [Professional service](#g-professional-service), [Managed service](#g-managed-service), [Infrastructure capacity](#g-infrastructure-capacity), [Building block](#g-building-block), [Enabling platform](#g-enabling-platform), [Application](#g-application), [API token metered](#g-api-token-metered), [Data product](#g-data-product), [Broker marketplace](#g-broker-marketplace), [bundle Offering Archetype](#g-bundle-offering-archetype)

### <a id="g-offering-cogs"></a>Offering COGS

A cost recorded for one Offering. It counts in that Offering's P&L.

<details>
<summary>Statements 17.10, 17.9</summary>

- [**17.10**](10-payments-equity-and-results.md#three-kinds-of-cost) Offering COGS is a cost recorded for one Offering and counts in that Offering’s P&L. (Payments, equity and results, Three kinds of cost)
- [**17.9**](10-payments-equity-and-results.md#three-kinds-of-cost) COGS means cost of goods sold. O2A distinguishes Offering COGS from General COGS. (Payments, equity and results, Three kinds of cost)

</details>

See also: [COGS](#g-cogs), [Offering](#g-offering), [P&L](#g-p-and-l), [General COGS](#g-general-cogs)

### <a id="g-offering-state"></a>Offering state

One of the states an Offering can be in: Draft, Active, Deprecated or Retired. An Offering is created in Draft, and only a Draft Offering can become Active.

- **Deprecated**: An Offering state in which the Offering accepts no new Purchases, since only Active Offerings do; deprecation preserves existing Billable Interface versions and existing Contracts. A Bundle that is not Retired becomes Deprecated when one of its components becomes Deprecated or Retired. ([10.23](08-offerings-and-composition.md#the-life-of-an-offering), [10.28](08-offerings-and-composition.md#the-life-of-an-offering), [10.29](08-offerings-and-composition.md#the-life-of-an-offering), [11.46](08-offerings-and-composition.md#changes-in-a-bundles-components))
- **Retired**: An Offering state in which the Offering accepts no new Purchases; retirement preserves existing Billable Interface versions and existing Contracts. A Retired Offering with a valid Addresses Relation still covers its Need, and the result shows Retired. ([10.23](08-offerings-and-composition.md#the-life-of-an-offering), [10.28](08-offerings-and-composition.md#the-life-of-an-offering), [10.29](08-offerings-and-composition.md#the-life-of-an-offering), [11.60](08-offerings-and-composition.md#need-coverage), [11.46](08-offerings-and-composition.md#changes-in-a-bundles-components))

<details>
<summary>Statements 10.23, 10.24, 10.25</summary>

- [**10.23**](08-offerings-and-composition.md#the-life-of-an-offering) Offering states are Draft, Active, Deprecated and Retired. (Offerings & Composition, The life of an Offering)
- [**10.24**](08-offerings-and-composition.md#the-life-of-an-offering) An Offering is created in Draft. (Offerings & Composition, The life of an Offering)
- [**10.25**](08-offerings-and-composition.md#the-life-of-an-offering) Only a Draft Offering can become Active. (Offerings & Composition, The life of an Offering)

</details>

See also: [Offering](#g-offering), [Draft](#g-draft), [Active](#g-active)

### <a id="g-offering-taxonomy"></a>Offering taxonomy

An organization's Offering Taxonomy Types together with their admitted connections.

<details>
<summary>Statement 11.23</summary>

- [**11.23**](08-offerings-and-composition.md#connections-in-the-offering-taxonomy) The Offering taxonomy of an organization is its Offering Taxonomy Types with their admitted connections. (Offerings & Composition, Connections in the Offering taxonomy)

</details>

See also: [Offering Taxonomy Type](#g-offering-taxonomy-type), [connection](#g-connection), [organization](#g-organization)

### <a id="g-offering-taxonomy-type"></a>Offering Taxonomy Type

An organization's classification of Offerings, configured in CA-OFFTAX.

<details>
<summary>Statements 8.11, 3.5</summary>

- [**8.11**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Taxonomy Type is an organization's classification of Offerings. (Offerings & Composition, How Offerings are classified)
- [**3.5**](06-configuration.md#seven-kinds-of-configuration-artifact) Offering Taxonomy Types (CA-OFFTAX) configures the organization's classifications of Offerings, the catalog items it makes available. (Configuration, Seven kinds of Configuration Artifact)

</details>

See also: [organization](#g-organization), [Offering](#g-offering), [CA-OFFTAX](#g-ca-offtax)

### <a id="g-offering-unit"></a>Offering Unit

The name of what the business equation counts, such as an hour, a seat or a call. It must remain distinct from Unit Type, which classifies Nodes.

<details>
<summary>Statements 9.54, 9.50</summary>

- [**9.54**](08-offerings-and-composition.md#what-each-equation-counts) Offering Unit names what the equation counts and must remain distinct from Unit Type, which classifies Nodes. (Offerings & Composition, What each equation counts)
- [**9.50**](08-offerings-and-composition.md#what-each-equation-counts) The Offering Unit names what is counted, such as an hour, a seat or a call. (Offerings & Composition, What each equation counts)

</details>

See also: [business equation](#g-business-equation), [Unit Type](#g-unit-type), [Node](#g-node)

### <a id="g-offering-wallet"></a>Offering Wallet

The Wallet that matches an Offering. Every Offering except an external Offering has exactly one, and it belongs to the owner of its Offering.

<details>
<summary>Statements 17.4, 17.5, 18.9</summary>

- [**17.4**](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) Every internal Node has exactly one default Wallet; every Offering except an external Offering has exactly one matching Offering Wallet. (Payments, equity and results, Wallets and the unit of account)
- [**17.5**](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) An Offering Wallet belongs to the owner of its Offering. (Payments, equity and results, Wallets and the unit of account)
- [**18.9**](10-payments-equity-and-results.md#payments-with-external-parties) An external Offering has no Wallet. A payment for it leaves a Wallet of the internal buyer. (Payments, equity and results, Payments with external parties)

</details>

See also: [Wallet](#g-wallet), [Offering](#g-offering), [external Offering](#g-external-offering), [Bundle Wallet](#g-bundle-wallet)

### <a id="g-operating-hierarchy"></a>operating hierarchy

*Also: internal operating hierarchy*

A rooted, acyclic tree of arbitrary depth with Root at the top. External Nodes stay outside it.

<details>
<summary>Statements 4.10, 4.9, 4.13</summary>

- [**4.10**](07-nodes.md#root-and-the-tree-of-nodes) The internal operating hierarchy is a rooted, acyclic tree of arbitrary depth. (Nodes, Root and the tree of Nodes)
- [**4.9**](07-nodes.md#root-and-the-tree-of-nodes) Root always occupies the top of the operating hierarchy. (Nodes, Root and the tree of Nodes)
- [**4.13**](07-nodes.md#nodes-outside-the-organization) An external Node represents a party outside the Root organization and stays outside its operating hierarchy. (Nodes, Nodes outside the organization)

</details>

See also: [Root](#g-root), [external Node](#g-external-node), [internal Node](#g-internal-node)

### <a id="g-operational"></a>operational

A condition of an organization. An organization is operational only when each artifact of its minimally required configuration basis is Validated or Iterated.

<details>
<summary>Statement 3.35</summary>

- [**3.35**](06-configuration.md#the-required-configuration-basis) An organization is operational only when each artifact of its minimally required configuration basis is Validated or Iterated. (Configuration, The required configuration basis)

</details>

See also: [organization](#g-organization), [minimally required configuration basis](#g-minimally-required-configuration-basis), [Validated](#g-validated), [Iterated](#g-iterated)

### <a id="g-oracle"></a>Oracle

An external information source, distinct from a person's human attestation. It is the named evidence source for current SLA and outcome Measurements.

<details>
<summary>Statement 9.9</summary>

- [**9.9**](08-offerings-and-composition.md#service-levels-and-measurements) Oracle denotes an external information source, distinct from a person’s human attestation, and is the named evidence source for current SLA and outcome Measurements. (Offerings & Composition, Service levels and Measurements)

</details>

See also: [Measurement](#g-measurement), [SLA](#g-sla)

### <a id="g-ordinary-offering"></a>ordinary Offering

An Offering that is neither a shared-service Offering nor an external Offering.

<details>
<summary>Statement 8.7</summary>

- [**8.7**](08-offerings-and-composition.md#kinds-of-offering-and-their-owners) An ordinary Offering is an Offering that is neither a shared-service Offering nor an external Offering. (Offerings & Composition, Kinds of Offering and their owners)

</details>

See also: [Offering](#g-offering), [shared-service Offering](#g-shared-service-offering), [external Offering](#g-external-offering)

### <a id="g-organization"></a>organization

Defined by the existence of its Root. Every organization has one Root.

<details>
<summary>Statements 4.6, 4.7</summary>

- [**4.6**](07-nodes.md#root-and-the-tree-of-nodes) An organization is defined by the existence of its Root. (Nodes, Root and the tree of Nodes)
- [**4.7**](07-nodes.md#root-and-the-tree-of-nodes) Every organization has one Root. (Nodes, Root and the tree of Nodes)

</details>

See also: [Root](#g-root)

### <a id="g-outcome-based"></a>Outcome based

A business equation of the Work and delivery family that multiplies the price per defined outcome by the number of achieved outcomes.

<details>
<summary>Statements 9.36, 9.33</summary>

- [**9.36**](08-offerings-and-composition.md#the-work-and-delivery-family) Outcome based multiplies the price per defined outcome by the number of achieved outcomes. (Offerings & Composition, The Work and delivery family)
- [**9.33**](08-offerings-and-composition.md#the-work-and-delivery-family) In the Work and delivery family the buyer pays for effort, a scope or an outcome; its equations are Time and materials, Fixed price per scope and Outcome based. (Offerings & Composition, The Work and delivery family)

</details>

See also: [business equation](#g-business-equation), [Work and delivery](#g-work-and-delivery)

### <a id="g-overdraft"></a>overdraft

A negative balance on a Wallet, which a Wallet may have. Overdraft does not imply credit, interest or a P&L cost.

<details>
<summary>Statement 17.8</summary>

- [**17.8**](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) A Wallet may have a negative balance; overdraft does not imply credit, interest or a P&L cost. (Payments, equity and results, Wallets and the unit of account)

</details>

See also: [Wallet](#g-wallet), [P&L](#g-p-and-l)

## P

### <a id="g-p-and-l"></a>P&L

*Also: profit and loss*

Profit and loss. It shows revenues, costs and margins for a selected period, calculated from recorded values.

<details>
<summary>Statement 19.1</summary>

- [**19.1**](10-payments-equity-and-results.md#what-a-pl-shows) P&L means profit and loss. It shows revenues, costs and margins for a selected period, calculated from recorded values. (Payments, equity and results, What a P&L shows)

</details>

See also: [recorded value](#g-recorded-value), [revenue](#g-revenue), [margin](#g-margin)

### <a id="g-p-and-l-objective"></a>P&L objective

*Also: objective*

A target margin, gross or net, expressed as a percentage of the corresponding revenue, that CA-PLMGMT may set for one Unit Type at one Node Lifecycle Stage, for comparison only.

<details>
<summary>Statements 19.29, 19.31, 19.34</summary>

- [**19.29**](10-payments-equity-and-results.md#pl-objectives) A P&L objective is a target margin that CA-PLMGMT may set for one Unit Type at one Node Lifecycle Stage. (Payments, equity and results, P&L objectives)
- [**19.31**](10-payments-equity-and-results.md#pl-objectives) A P&L objective names one margin, gross or net, and is a percentage of the corresponding revenue. (Payments, equity and results, P&L objectives)
- [**19.34**](10-payments-equity-and-results.md#pl-objectives) A P&L objective serves comparison only: it never changes how a P&L is calculated and it is never a recorded value. (Payments, equity and results, P&L objectives)

</details>

See also: [CA-PLMGMT](#g-ca-plmgmt), [Unit Type](#g-unit-type), [Node Lifecycle Stage](#g-node-lifecycle-stage), [margin](#g-margin)

### <a id="g-parametric-subscription"></a>Parametric subscription

A business equation of the Access per period family that adds a base amount to the sum of named parameter values multiplied by their coefficients. Only the base uses the covered-day proportion.

<details>
<summary>Statements 9.27, 9.23</summary>

- [**9.27**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) Parametric subscription adds a base amount to the sum of named parameter values multiplied by their coefficients. Only the base uses the covered-day proportion. (Offerings & Composition, The Access per period and Hybrid families)
- [**9.23**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) In the Access per period family the buyer pays for access over the period; its equations are Flat subscription, Per seat, Plan and Parametric subscription. (Offerings & Composition, The Access per period and Hybrid families)

</details>

See also: [business equation](#g-business-equation), [Access per period](#g-access-per-period), [family](#g-family)

### <a id="g-parent"></a>Parent

*Also: parent*

Parent describes a relationship between Nodes. A Node can be Parent to other Nodes when the applicable Unit Types permit that relationship.

<details>
<summary>Statements 5.22, 5.5</summary>

- [**5.22**](07-nodes.md#the-container-archetype) Container is a Node archetype; Parent describes a relationship between Nodes. (Nodes, The Container archetype)
- [**5.5**](07-nodes.md#who-may-be-parent-of-whom) A Node can be Parent to other Nodes when the applicable Unit Types permit that relationship. (Nodes, Who may be Parent of whom)

</details>

See also: [Node](#g-node), [Unit Type](#g-unit-type), [Container](#g-container), [Node archetype](#g-node-archetype), [hierarchy permission](#g-hierarchy-permission), [operating hierarchy](#g-operating-hierarchy)

### <a id="g-payer"></a>payer

The Node configured to pay a consuming Node's shared-service charges: the same Node, its Parent or Root, independent of the payment model. The charge is Fixed Cost of the payer.

<details>
<summary>Statements 10.17, 10.21, 10.19</summary>

- [**10.17**](08-offerings-and-composition.md#who-pays-a-shared-service-charge) Each consuming Node has a configured payer, independent of the payment model: the same Node, its Parent or Root. (Offerings & Composition, Who pays a shared-service charge)
- [**10.21**](08-offerings-and-composition.md#who-pays-a-shared-service-charge) A shared-service charge is revenue on its Offering and Fixed Cost of its payer. (Offerings & Composition, Who pays a shared-service charge)
- [**10.19**](08-offerings-and-composition.md#who-pays-a-shared-service-charge) The consuming Node still supplies the revenue or headcount basis when its Parent or Root pays. (Offerings & Composition, Who pays a shared-service charge)

</details>

See also: [consuming Node](#g-consuming-node), [shared-service charge](#g-shared-service-charge), [payment model](#g-payment-model), [Parent](#g-parent), [Root](#g-root), [Fixed Cost](#g-fixed-cost), [manual sale](#g-manual-sale)

### <a id="g-payment"></a>payment

A recorded amount that leaves a Wallet, lands on a Wallet, or both. A payment to an external Node leaves the tracked Wallets and a payment from an external Node enters them. A payment can carry tags.

<details>
<summary>Statements 17.3, 18.8, 14.13</summary>

- [**17.3**](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) A payment is a recorded amount that leaves a Wallet, lands on a Wallet, or both. (Payments, equity and results, Wallets and the unit of account)
- [**18.8**](10-payments-equity-and-results.md#payments-with-external-parties) A payment to an external Node leaves the tracked Wallets, and a payment from an external Node enters them. (Payments, equity and results, Payments with external parties)
- [**14.13**](09-contracts.md#tags-and-where-they-come-from) A tag is a label; a payment, an Offering or a Contract can carry zero or more tags. (Contracts, Tags and where they come from)

</details>

See also: [Wallet](#g-wallet), [external Node](#g-external-node), [tag](#g-tag)

### <a id="g-payment-model"></a>payment model

One of three models a shared-service Offering explicitly selects: Percentage of Revenue, Fixed per Employee or Fixed Allocation. The selected payment model uses its matching parameter; the other payment parameters do not apply.

<details>
<summary>Statements 10.9, 10.14, 10.15</summary>

- [**10.9**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Each shared-service Offering explicitly selects one payment model: Percentage of Revenue, Fixed per Employee or Fixed Allocation. (Offerings & Composition, How a shared service is charged)
- [**10.14**](08-offerings-and-composition.md#how-a-shared-service-is-charged) The selected payment model uses its matching parameter; the other payment parameters do not apply. (Offerings & Composition, How a shared service is charged)
- [**10.15**](08-offerings-and-composition.md#how-a-shared-service-is-charged) CA-SHRSVC supplies optional parameter defaults; it never selects a payment model implicitly. (Offerings & Composition, How a shared service is charged)

</details>

See also: [shared-service Offering](#g-shared-service-offering), [Percentage of Revenue](#g-percentage-of-revenue), [Fixed per Employee](#g-fixed-per-employee), [Fixed Allocation](#g-fixed-allocation), [CA-SHRSVC](#g-ca-shrsvc)

### <a id="g-pending"></a>Pending

The state of a Milestone that has not been accepted. Its only transition is to Reached.

<details>
<summary>Statements 12.23, 12.22</summary>

- [**12.23**](09-contracts.md#milestones-and-their-acceptance) Pending means the Milestone has not been accepted; Reached means it has been accepted. (Contracts, Milestones and their acceptance)
- [**12.22**](09-contracts.md#milestones-and-their-acceptance) Milestone states are Pending and Reached; the only transition is Pending → Reached. (Contracts, Milestones and their acceptance)

</details>

See also: [Milestone](#g-milestone), [Reached](#g-reached), [acceptance](#g-acceptance)

### <a id="g-per-seat"></a>Per seat

A business equation of the Access per period family that multiplies the seat rate by the seat count. The terms select the peak, average or end-of-period count.

<details>
<summary>Statements 9.25, 9.23</summary>

- [**9.25**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) Per seat multiplies the seat rate by the seat count. The terms select the peak, average or end-of-period count. (Offerings & Composition, The Access per period and Hybrid families)
- [**9.23**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) In the Access per period family the buyer pays for access over the period; its equations are Flat subscription, Per seat, Plan and Parametric subscription. (Offerings & Composition, The Access per period and Hybrid families)

</details>

See also: [Access per period](#g-access-per-period), [business equation](#g-business-equation)

### <a id="g-percentage-of-revenue"></a>Percentage of Revenue

A payment model that applies the shared-service Offering's selected percentage to the consuming Node's revenue.

<details>
<summary>Statements 10.10, 10.9</summary>

- [**10.10**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Percentage of Revenue applies the Offering's selected percentage to the consuming Node's revenue. (Offerings & Composition, How a shared service is charged)
- [**10.9**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Each shared-service Offering explicitly selects one payment model: Percentage of Revenue, Fixed per Employee or Fixed Allocation. (Offerings & Composition, How a shared service is charged)

</details>

See also: [payment model](#g-payment-model), [shared-service Offering](#g-shared-service-offering), [consuming Node](#g-consuming-node), [revenue](#g-revenue)

### <a id="g-percentage-take"></a>Percentage take

A business equation of the Intermediation family that applies an agreed percentage to the sum of referenced transaction amounts.

<details>
<summary>Statements 9.44, 9.38</summary>

- [**9.44**](08-offerings-and-composition.md#transaction-fee-and-percentage-take) Percentage take applies an agreed percentage to the sum of referenced transaction amounts. (Offerings & Composition, Transaction fee and Percentage take)
- [**9.38**](08-offerings-and-composition.md#the-intermediation-family-and-referenced-transactions) In the Intermediation family the buyer pays for the settlement of a flow; its equations are Transaction fee and Percentage take. (Offerings & Composition, The Intermediation family and referenced transactions)

</details>

See also: [business equation](#g-business-equation), [Intermediation](#g-intermediation), [referenced transaction](#g-referenced-transaction), [take](#g-take)

### <a id="g-person-holder"></a>Person holder

A Cap Table holder who is an individual person and not a Node.

<details>
<summary>Statement 20.3</summary>

- [**20.3**](10-payments-equity-and-results.md#what-a-cap-table-records) Cap Table holders may be Nodes or individual persons; a Person holder is not a Node, while an outside legal entity uses an external Node. (Payments, equity and results, What a Cap Table records)

</details>

See also: [Cap Table holder](#g-cap-table-holder), [Node](#g-node)

### <a id="g-plan"></a>Plan

A business equation of the Access per period family that charges the fee of each selected plan in proportion to the days spent on that plan during the billing period.

<details>
<summary>Statements 9.26, 9.23</summary>

- [**9.26**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) Plan charges the fee of each selected plan in proportion to the days spent on that plan during the billing period. (Offerings & Composition, The Access per period and Hybrid families)
- [**9.23**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) In the Access per period family the buyer pays for access over the period; its equations are Flat subscription, Per seat, Plan and Parametric subscription. (Offerings & Composition, The Access per period and Hybrid families)

</details>

See also: [Access per period](#g-access-per-period), [billing period](#g-billing-period), [business equation](#g-business-equation)

### <a id="g-plane"></a>plane

A grouping of Relation types by purpose. There are five planes: structural, alternative, commercial, lifecycle and demand. Each Relation type belongs to one, and the type determines the plane.

- **structural plane**: Holds Depends On, Composes Into, Instance Of and Aggregates. ([11.6](08-offerings-and-composition.md#the-structural-plane), [11.5](08-offerings-and-composition.md#what-a-relation-is))
- **alternative plane**: Holds Substitutable. ([11.18](08-offerings-and-composition.md#relations-outside-the-structural-plane), [11.5](08-offerings-and-composition.md#what-a-relation-is))
- **commercial plane**: Holds Complements. ([11.19](08-offerings-and-composition.md#relations-outside-the-structural-plane), [11.5](08-offerings-and-composition.md#what-a-relation-is))
- **lifecycle plane**: Holds Replaces. ([11.20](08-offerings-and-composition.md#relations-outside-the-structural-plane), [11.5](08-offerings-and-composition.md#what-a-relation-is))
- **demand plane**: Holds Addresses. ([11.21](08-offerings-and-composition.md#relations-outside-the-structural-plane), [11.5](08-offerings-and-composition.md#what-a-relation-is))

<details>
<summary>Statement 11.5</summary>

- [**11.5**](08-offerings-and-composition.md#what-a-relation-is) A plane groups Relation types by purpose. Each Relation type belongs to one of five planes: structural, alternative, commercial, lifecycle or demand. The type determines the plane. (Offerings & Composition, What a Relation is)

</details>

See also: [Relation type](#g-relation-type), [Relation](#g-relation)

### <a id="g-platform"></a>platform

*Also: platform Offering*

The Offering at the target end of an Instance Of Relation, of which the Offering at the source end is one instance. Its cost is divided among its instances by the multiplicity.

<details>
<summary>Statements 11.9, 11.49</summary>

- [**11.9**](08-offerings-and-composition.md#the-structural-plane) An Instance Of Relation points from an Offering to the platform Offering of which it is one instance. Its multiplicity states among how many instances the cost of the platform is divided. (Offerings & Composition, The structural plane)
- [**11.49**](08-offerings-and-composition.md#how-composed-cost-is-calculated) Each component contributes the amount that its own published Billable Interface gives for the period with the inputs supplied for it; a platform contributes that amount divided by the multiplicity. (Offerings & Composition, How composed cost is calculated)

</details>

See also: [Instance Of](#g-instance-of), [multiplicity](#g-multiplicity), [composed cost](#g-composed-cost), [Offering](#g-offering)

### <a id="g-prerequisite"></a>prerequisite

The Offering depended on in a prerequisite dependency. A prerequisite can be marked required, and an Offering cannot become Active while one of its required prerequisites is not Active.

<details>
<summary>Statements 11.14, 11.15, 11.16</summary>

- [**11.14**](08-offerings-and-composition.md#two-senses-of-depends-on) In a prerequisite dependency, the buyer must already have the Offering depended on: the buyer buys both Offerings, each from its own seller, and the prices add up. (Offerings & Composition, Two senses of Depends On)
- [**11.15**](08-offerings-and-composition.md#two-senses-of-depends-on) A prerequisite can be marked required. The mark affects only the activation of the dependent Offering. (Offerings & Composition, Two senses of Depends On)
- [**11.16**](08-offerings-and-composition.md#two-senses-of-depends-on) An Offering cannot become Active while one of its required prerequisites is not Active. (Offerings & Composition, Two senses of Depends On)

</details>

See also: [prerequisite dependency](#g-prerequisite-dependency), [Depends On](#g-depends-on), [Offering](#g-offering), [Active](#g-active)

### <a id="g-prerequisite-dependency"></a>prerequisite dependency

A Depends On Relation in the prerequisite sense: the buyer must already have the Offering depended on, buys both Offerings, each from its own seller, and the prices add up.

- **required**: A prerequisite can be marked required. The mark affects only the activation of the dependent Offering: an Offering cannot become Active while one of its required prerequisites is not Active. ([11.15](08-offerings-and-composition.md#two-senses-of-depends-on), [11.16](08-offerings-and-composition.md#two-senses-of-depends-on))

<details>
<summary>Statements 11.14, 11.12</summary>

- [**11.14**](08-offerings-and-composition.md#two-senses-of-depends-on) In a prerequisite dependency, the buyer must already have the Offering depended on: the buyer buys both Offerings, each from its own seller, and the prices add up. (Offerings & Composition, Two senses of Depends On)
- [**11.12**](08-offerings-and-composition.md#two-senses-of-depends-on) A Depends On Relation has one of two senses: encapsulated or prerequisite. (Offerings & Composition, Two senses of Depends On)

</details>

See also: [Depends On](#g-depends-on), [sense](#g-sense), [prerequisite](#g-prerequisite), [buyer](#g-buyer), [seller](#g-seller), [Offering](#g-offering), [Active](#g-active), [composed cost](#g-composed-cost)

### <a id="g-professional-service"></a>Professional service

An Offering Archetype that permits Time and materials, Fixed price per scope, Flat subscription and Outcome based. Its suggested default is Time and materials.

<details>
<summary>Statements 9.59, 8.15</summary>

- [**9.59**](08-offerings-and-composition.md#what-each-offering-archetype-permits) Professional service permits Time and materials, Fixed price per scope, Flat subscription and Outcome based. Its suggested default is Time and materials. (Offerings & Composition, What each Offering Archetype permits)
- [**8.15**](08-offerings-and-composition.md#how-offerings-are-classified) An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional. (Offerings & Composition, How Offerings are classified)

</details>

See also: [Offering Archetype](#g-offering-archetype), [Time and materials](#g-time-and-materials), [Fixed price per scope](#g-fixed-price-per-scope), [Outcome based](#g-outcome-based)

### <a id="g-proportional-to-headcount"></a>Proportional to headcount

An allocation method that divides the general pool in proportion to the allocation headcount stated on each Offering that takes part.

<details>
<summary>Statements 19.17, 19.11</summary>

- [**19.17**](10-payments-equity-and-results.md#the-four-allocation-methods) Proportional to headcount divides the general pool in proportion to the allocation headcount stated on each Offering that takes part. (Payments, equity and results, The four allocation methods)
- [**19.11**](10-payments-equity-and-results.md#dividing-the-general-pool) O2A defines four allocation methods: Proportional to revenue, Equal split, Proportional to headcount and Weighted. (Payments, equity and results, Dividing the general pool)

</details>

See also: [allocation method](#g-allocation-method), [general pool](#g-general-pool), [allocation headcount](#g-allocation-headcount), [Offering](#g-offering)

### <a id="g-proportional-to-revenue"></a>Proportional to revenue

An allocation method that divides the general pool in proportion to the net revenue of each Offering that takes part in the allocation.

<details>
<summary>Statements 19.15, 19.11</summary>

- [**19.15**](10-payments-equity-and-results.md#the-four-allocation-methods) Proportional to revenue divides the general pool in proportion to the net revenue of each Offering that takes part in the allocation. (Payments, equity and results, The four allocation methods)
- [**19.11**](10-payments-equity-and-results.md#dividing-the-general-pool) O2A defines four allocation methods: Proportional to revenue, Equal split, Proportional to headcount and Weighted. (Payments, equity and results, Dividing the general pool)

</details>

See also: [allocation method](#g-allocation-method), [general pool](#g-general-pool), [net revenue](#g-net-revenue), [Offering](#g-offering)

### <a id="g-purchase"></a>Purchase

A Contract through which one Node buys exactly one Offering from another Node. It is one of the three Contract types.

<details>
<summary>Statements 13.1, 12.2</summary>

- [**13.1**](09-contracts.md#what-a-purchase-is) A Purchase is a Contract through which one Node buys exactly one Offering from another Node. (Contracts, What a Purchase is)
- [**12.2**](09-contracts.md#what-a-contract-is) O2A recognizes exactly these Contract types: Purchase, Revenue Split and Investment. (Contracts, What a Contract is)

</details>

See also: [Contract](#g-contract), [Contract type](#g-contract-type), [Offering](#g-offering), [buyer](#g-buyer)

## R

### <a id="g-reached"></a>Reached

The state of a Milestone that has been accepted. A Milestone becomes Reached only from Pending.

<details>
<summary>Statements 12.23, 12.22</summary>

- [**12.23**](09-contracts.md#milestones-and-their-acceptance) Pending means the Milestone has not been accepted; Reached means it has been accepted. (Contracts, Milestones and their acceptance)
- [**12.22**](09-contracts.md#milestones-and-their-acceptance) Milestone states are Pending and Reached; the only transition is Pending → Reached. (Contracts, Milestones and their acceptance)

</details>

See also: [Milestone](#g-milestone), [Pending](#g-pending), [acceptance](#g-acceptance)

### <a id="g-realized-cost"></a>realized cost

The cost that an internal buyer reads from the payments under a Purchase.

<details>
<summary>Statement 11.54</summary>

- [**11.54**](08-offerings-and-composition.md#composed-cost-and-realized-cost) Realized cost is the cost that an internal buyer reads from the payments under a Purchase. (Offerings & Composition, Composed cost and realized cost)

</details>

See also: [buyer](#g-buyer), [payment](#g-payment), [Purchase](#g-purchase), [composed cost](#g-composed-cost)

### <a id="g-recorded-value"></a>recorded value

A value that describes something that happened. Every value is authored, recorded or derived.

<details>
<summary>Statements 2.6, 2.4</summary>

- [**2.6**](05-language-configuration-implementation.md#authored-recorded-and-derived-values) A recorded value describes something that happened. (Language, configuration, implementation, Authored, recorded and derived values)
- [**2.4**](05-language-configuration-implementation.md#authored-recorded-and-derived-values) Every value is authored, recorded or derived. (Language, configuration, implementation, Authored, recorded and derived values)

</details>

See also: [authored value](#g-authored-value), [derived value](#g-derived-value)

### <a id="g-referenced-transaction"></a>referenced transaction

A transaction that names its buyer, the buyer's Purchase of the intermediary Offering, the seller Offering and the amount of the transaction. Transaction fee counts referenced transactions; Percentage take sums their amounts.

<details>
<summary>Statements 9.40, 9.43, 9.44</summary>

- [**9.40**](08-offerings-and-composition.md#the-intermediation-family-and-referenced-transactions) Each referenced transaction names its buyer, the buyer's Purchase of the intermediary Offering, the seller Offering and the amount of the transaction. (Offerings & Composition, The Intermediation family and referenced transactions)
- [**9.43**](08-offerings-and-composition.md#transaction-fee-and-percentage-take) Transaction fee multiplies the fee per transaction by the number of referenced transactions. (Offerings & Composition, Transaction fee and Percentage take)
- [**9.44**](08-offerings-and-composition.md#transaction-fee-and-percentage-take) Percentage take applies an agreed percentage to the sum of referenced transaction amounts. (Offerings & Composition, Transaction fee and Percentage take)

</details>

See also: [buyer](#g-buyer), [Purchase](#g-purchase), [intermediary Offering](#g-intermediary-offering), [seller Offering](#g-seller-offering), [Aggregates](#g-aggregates)

### <a id="g-relation"></a>Relation

Connects an Offering to an Offering in a specified direction and with a specified type. An Addresses Relation instead connects an Offering to a Need category.

<details>
<summary>Statement 11.3</summary>

- [**11.3**](08-offerings-and-composition.md#what-a-relation-is) A Relation connects an Offering to an Offering in a specified direction and with a specified type, except Addresses, which connects an Offering to a Need category. (Offerings & Composition, What a Relation is)

</details>

See also: [Offering](#g-offering), [Relation type](#g-relation-type), [Addresses](#g-addresses), [Need](#g-need)

### <a id="g-relation-type"></a>Relation type

The type of a Relation. O2A defines exactly eight: Depends On, Composes Into, Instance Of, Aggregates, Substitutable, Complements, Replaces and Addresses. Each belongs to one of five planes.

<details>
<summary>Statements 11.4, 11.5, 11.3</summary>

- [**11.4**](08-offerings-and-composition.md#what-a-relation-is) O2A defines exactly eight Relation types: Depends On, Composes Into, Instance Of, Aggregates, Substitutable, Complements, Replaces and Addresses. (Offerings & Composition, What a Relation is)
- [**11.5**](08-offerings-and-composition.md#what-a-relation-is) A plane groups Relation types by purpose. Each Relation type belongs to one of five planes: structural, alternative, commercial, lifecycle or demand. The type determines the plane. (Offerings & Composition, What a Relation is)
- [**11.3**](08-offerings-and-composition.md#what-a-relation-is) A Relation connects an Offering to an Offering in a specified direction and with a specified type, except Addresses, which connects an Offering to a Need category. (Offerings & Composition, What a Relation is)

</details>

See also: [Relation](#g-relation), [plane](#g-plane), [Depends On](#g-depends-on), [Addresses](#g-addresses)

### <a id="g-repayment"></a>repayment

The borrower's return of the amount of a loan to the lender. It is recorded as one or more Direct Transfers from the borrower to the lender; each names the loan it repays.

<details>
<summary>Statements 18.25, 18.22, 18.20</summary>

- [**18.25**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) The repayment of the amount of a loan is recorded as one or more Direct Transfers from the borrower to the lender; each names the loan it repays. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.22**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A Direct Transfer that records an amount released by an Investment, a payout of retained revenue, the repayment of a loan or the payment of its interest is never a loan. (Payments, equity and results, Direct Transfers outside the P&L)
- [**18.20**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A Direct Transfer changes Wallet balances and never appears in a P&L. (Payments, equity and results, Direct Transfers outside the P&L)

</details>

See also: [loan](#g-loan), [borrower](#g-borrower), [lender](#g-lender), [repayment date](#g-repayment-date), [interest](#g-interest), [Direct Transfer](#g-direct-transfer), [P&L](#g-p-and-l)

### <a id="g-repayment-date"></a>repayment date

The date, which a loan can state, by which the borrower repays the amount of the loan and pays any interest.

<details>
<summary>Statement 18.23</summary>

- [**18.23**](10-payments-equity-and-results.md#direct-transfers-outside-the-pl) A loan can state a repayment date, the date by which the borrower repays its amount and pays any interest. (Payments, equity and results, Direct Transfers outside the P&L)

</details>

See also: [loan](#g-loan), [repayment](#g-repayment), [interest](#g-interest), [borrower](#g-borrower)

### <a id="g-replaces"></a>Replaces

A Relation type of the lifecycle plane. It records that one Offering is the successor of another, and by itself it changes the state of no Offering.

<details>
<summary>Statements 11.20, 11.4, 11.5</summary>

- [**11.20**](08-offerings-and-composition.md#relations-outside-the-structural-plane) Replaces belongs to the lifecycle plane: it records that one Offering is the successor of another. By itself it changes the state of no Offering. (Offerings & Composition, Relations outside the structural plane)
- [**11.4**](08-offerings-and-composition.md#what-a-relation-is) O2A defines exactly eight Relation types: Depends On, Composes Into, Instance Of, Aggregates, Substitutable, Complements, Replaces and Addresses. (Offerings & Composition, What a Relation is)
- [**11.5**](08-offerings-and-composition.md#what-a-relation-is) A plane groups Relation types by purpose. Each Relation type belongs to one of five planes: structural, alternative, commercial, lifecycle or demand. The type determines the plane. (Offerings & Composition, What a Relation is)

</details>

See also: [Relation type](#g-relation-type), [plane](#g-plane), [Offering](#g-offering), [Offering state](#g-offering-state)

### <a id="g-resale"></a>resale

A supplier invoice in bulk, without transaction data for each buyer. A resale computes no take: the reseller records the supplier cost and the sale of its own Offering.

<details>
<summary>Statement 9.49</summary>

- [**9.49**](08-offerings-and-composition.md#transaction-fee-and-percentage-take) A supplier invoice in bulk, without transaction data for each buyer, is a resale and computes no take: the reseller records the supplier cost and the sale of its own Offering. (Offerings & Composition, Transaction fee and Percentage take)

</details>

See also: [take](#g-take), [Offering](#g-offering)

### <a id="g-revenue"></a>revenue

Offering revenue: its sales, less amounts Revenue Splits route away, plus shared revenue routed to it. Node revenue: its Offerings' revenue, revenue belonging to no Offering, and shared revenue routed to its default Wallet.

<details>
<summary>Statements 19.20, 19.24, 19.25, 19.2</summary>

- [**19.20**](10-payments-equity-and-results.md#revenue-and-margins-of-an-offering) The revenue of an Offering is the revenue of its sales, less what Revenue Splits route away from its Offering Wallet, plus the shared revenue routed to its Offering Wallet. (Payments, equity and results, Revenue and margins of an Offering)
- [**19.24**](10-payments-equity-and-results.md#revenue-and-margins-of-a-node) The revenue of a Node is the revenue of its Offerings, plus its revenue that belongs to no Offering, plus the shared revenue routed to its default Wallet. (Payments, equity and results, Revenue and margins of a Node)
- [**19.25**](10-payments-equity-and-results.md#revenue-and-margins-of-a-node) The revenue of Root also includes the part of each Bundle's revenue that the Bundle's Revenue Split leaves unallocated. (Payments, equity and results, Revenue and margins of a Node)
- [**19.2**](10-payments-equity-and-results.md#what-a-pl-shows) Revenue, cost totals, gross margin, net margin and margin percentages of a P&L are derived values. (Payments, equity and results, What a P&L shows)

</details>

See also: [Revenue Split](#g-revenue-split), [shared revenue](#g-shared-revenue), [Offering Wallet](#g-offering-wallet), [default Wallet](#g-default-wallet)

### <a id="g-revenue-allocation"></a>revenue allocation

The allocation of revenue a Revenue Split makes through Fixed Percentage shares. A Joint Venture carries one among its constructors, independent of its Cap Table allocation.

<details>
<summary>Statements 14.4, 15.14, 15.15</summary>

- [**14.4**](09-contracts.md#what-a-revenue-split-is) A Revenue Split allocates revenue through Fixed Percentage shares. (Contracts, What a Revenue Split is)
- [**15.14**](09-contracts.md#constructors-and-their-two-allocations) A Joint Venture carries two allocations among its constructors: a Cap Table allocation for its contract node and a revenue allocation. (Contracts, Constructors and their two allocations)
- [**15.15**](09-contracts.md#constructors-and-their-two-allocations) The Joint Venture Cap Table allocation is independent from its revenue allocation. (Contracts, Constructors and their two allocations)

</details>

See also: [Revenue Split](#g-revenue-split), [Joint Venture](#g-joint-venture), [Cap Table allocation](#g-cap-table-allocation)

### <a id="g-revenue-split"></a>Revenue Split

A Contract that routes inbound revenue from its source collection points to its destinations through Fixed Percentage shares. It has one of three variants: Standalone, Bundle Linked or Joint Venture.

<details>
<summary>Statements 14.2, 14.4, 14.8, 12.2</summary>

- [**14.2**](09-contracts.md#what-a-revenue-split-is) A Revenue Split routes inbound revenue from its source collection points to its destinations. Each destination is either an external Node or a collection point of an internal Node. (Contracts, What a Revenue Split is)
- [**14.4**](09-contracts.md#what-a-revenue-split-is) A Revenue Split allocates revenue through Fixed Percentage shares. (Contracts, What a Revenue Split is)
- [**14.8**](09-contracts.md#the-three-revenue-split-variants) A Revenue Split has one of three variants: Standalone, Bundle Linked or Joint Venture. (Contracts, The three Revenue Split variants)
- [**12.2**](09-contracts.md#what-a-contract-is) O2A recognizes exactly these Contract types: Purchase, Revenue Split and Investment. (Contracts, What a Contract is)

</details>

See also: [collection point](#g-collection-point), [destination](#g-destination), [Contract type](#g-contract-type), [Standalone Revenue Split](#g-standalone-revenue-split), [Bundle Linked Revenue Split](#g-bundle-linked-revenue-split), [Joint Venture](#g-joint-venture), [selection rule](#g-selection-rule), [Direct Transfer](#g-direct-transfer)

### <a id="g-root"></a>Root

*Also: organization Root, organization root*

Root is the Node at the top of an organization's operating hierarchy. Every organization has one Root, and an organization is defined by the existence of its Root.

<details>
<summary>Statements 4.8, 4.9, 4.7, 4.6</summary>

- [**4.8**](07-nodes.md#root-and-the-tree-of-nodes) The organization Root is itself a Node. (Nodes, Root and the tree of Nodes)
- [**4.9**](07-nodes.md#root-and-the-tree-of-nodes) Root always occupies the top of the operating hierarchy. (Nodes, Root and the tree of Nodes)
- [**4.7**](07-nodes.md#root-and-the-tree-of-nodes) Every organization has one Root. (Nodes, Root and the tree of Nodes)
- [**4.6**](07-nodes.md#root-and-the-tree-of-nodes) An organization is defined by the existence of its Root. (Nodes, Root and the tree of Nodes)

</details>

See also: [Node](#g-node), [operating hierarchy](#g-operating-hierarchy), [organization](#g-organization)

### <a id="g-routed-amount"></a>routed amount

An amount that a Revenue Split routes from a source collection point to a destination. It keeps the reference to the Offering whose sale produced it, and a P&L reads it as it was recorded.

<details>
<summary>Statements 19.8, 19.9, 14.2</summary>

- [**19.8**](10-payments-equity-and-results.md#routed-revenue-in-a-pl) A routed amount keeps the reference to the Offering whose sale produced it; an amount routed from a manual sale names no Offering. (Payments, equity and results, Routed revenue in a P&L)
- [**19.9**](10-payments-equity-and-results.md#routed-revenue-in-a-pl) A P&L reads the routed amounts as they were recorded; it neither performs nor recalculates a Revenue Split. (Payments, equity and results, Routed revenue in a P&L)
- [**14.2**](09-contracts.md#what-a-revenue-split-is) A Revenue Split routes inbound revenue from its source collection points to its destinations. Each destination is either an external Node or a collection point of an internal Node. (Contracts, What a Revenue Split is)

</details>

See also: [Revenue Split](#g-revenue-split), [collection point](#g-collection-point), [destination](#g-destination), [Offering](#g-offering), [P&L](#g-p-and-l)

## S

### <a id="g-selection-rule"></a>selection rule

The rule by which a Revenue Split selects incoming revenue at its source collection point, according to the presence of a tag or any other agreed rule system. Without one, the Revenue Split applies to all incoming revenue there. A payment it excludes remains whole at the source collection point.

<details>
<summary>Statements 14.18, 14.19, 14.23</summary>

- [**14.18**](09-contracts.md#selecting-revenue-for-a-split) A Revenue Split can select incoming revenue at its source collection point according to the presence of a tag or any other agreed rule systems. (Contracts, Selecting revenue for a split)
- [**14.19**](09-contracts.md#selecting-revenue-for-a-split) Without a selection rule, the Revenue Split applies to all incoming revenue at its source collection point. (Contracts, Selecting revenue for a split)
- [**14.23**](09-contracts.md#selecting-revenue-for-a-split) A payment that the selection rule excludes remains whole at the source collection point. (Contracts, Selecting revenue for a split)

</details>

See also: [Revenue Split](#g-revenue-split), [collection point](#g-collection-point), [tag](#g-tag), [tag filter](#g-tag-filter)

### <a id="g-seller"></a>seller

*Also: Purchase seller, selling Node*

The Node that sells through a Purchase or a manual sale. An external Node can sell its external Offerings through a Purchase, never through a manual sale.

<details>
<summary>Statements 13.3, 6.1, 18.17</summary>

- [**13.3**](09-contracts.md#what-a-purchase-is) A seller is the Node that sells through a Purchase or a manual sale. (Contracts, What a Purchase is)
- [**6.1**](07-nodes.md#the-roles-of-an-external-node) An external Node may act as a Contract party, Purchase buyer, seller of its external Offerings, investor, holder of another Node’s equity, Revenue Split destination, lender or borrower. (Nodes, The roles of an external Node)
- [**18.17**](10-payments-equity-and-results.md#a-manual-sale) An external Node cannot be the seller in a manual sale. (Payments, equity and results, A manual sale)

</details>

See also: [buyer](#g-buyer), [Purchase](#g-purchase), [manual sale](#g-manual-sale), [external Node](#g-external-node), [seller Offering](#g-seller-offering)

### <a id="g-seller-offering"></a>seller Offering

The Offering at the source end of an Aggregates Relation, which points to the Offering of an intermediary.

<details>
<summary>Statements 11.10, 9.41</summary>

- [**11.10**](08-offerings-and-composition.md#the-structural-plane) An Aggregates Relation points from a seller Offering to the Offering of an intermediary. (Offerings & Composition, The structural plane)
- [**9.41**](08-offerings-and-composition.md#the-intermediation-family-and-referenced-transactions) A referenced transaction requires an Aggregates Relation from the seller Offering to the intermediary Offering that holds when the transaction occurs. (Offerings & Composition, The Intermediation family and referenced transactions)

</details>

See also: [Aggregates](#g-aggregates), [intermediary Offering](#g-intermediary-offering), [intermediary](#g-intermediary), [referenced transaction](#g-referenced-transaction)

### <a id="g-sense"></a>sense

A Depends On Relation has one of two senses: encapsulated or prerequisite. Only a Depends On Relation has a sense.

<details>
<summary>Statements 11.12, 11.17</summary>

- [**11.12**](08-offerings-and-composition.md#two-senses-of-depends-on) A Depends On Relation has one of two senses: encapsulated or prerequisite. (Offerings & Composition, Two senses of Depends On)
- [**11.17**](08-offerings-and-composition.md#two-senses-of-depends-on) Only a Depends On Relation has a sense, and only an Instance Of Relation has a multiplicity. (Offerings & Composition, Two senses of Depends On)

</details>

See also: [Depends On](#g-depends-on), [encapsulated dependency](#g-encapsulated-dependency), [prerequisite dependency](#g-prerequisite-dependency)

### <a id="g-shared-revenue"></a>shared revenue

An amount routed to a Wallet and read apart from the sales of Offerings: an internal Node reads it on its default Wallet, and an Offering reads it on its Offering Wallet.

<details>
<summary>Statements 19.5, 19.6</summary>

- [**19.5**](10-payments-equity-and-results.md#routed-revenue-in-a-pl) An internal Node reads an amount routed to its default Wallet as shared revenue, separate from the sales of its own Offerings. (Payments, equity and results, Routed revenue in a P&L)
- [**19.6**](10-payments-equity-and-results.md#routed-revenue-in-a-pl) An amount routed to an Offering Wallet is shared revenue of that Offering, read apart from its sales, and counts in that Offering's margin. (Payments, equity and results, Routed revenue in a P&L)

</details>

See also: [internal Node](#g-internal-node), [default Wallet](#g-default-wallet), [Offering Wallet](#g-offering-wallet), [Offering](#g-offering)

### <a id="g-shared-service"></a>Shared Service

*Also: shared service*

A service shared within the organization. A Node provides it through a shared-service Offering to the whole organization and it gets paid through a tax-like model and not purchased.

<details>
<summary>Statements 10.1, 10.6, 10.8, 10.9</summary>

- [**10.1**](08-offerings-and-composition.md#what-a-shared-service-offering-is) A shared-service Offering is an Offering through which a Node provides a service shared within the organization. (Offerings & Composition, What a shared-service Offering is)
- [**10.6**](08-offerings-and-composition.md#what-a-shared-service-offering-is) The consuming Node is the Node that uses the shared-service Offering. (Offerings & Composition, What a shared-service Offering is)
- [**10.8**](08-offerings-and-composition.md#what-a-shared-service-offering-is) A shared-service Offering has no Purchase. (Offerings & Composition, What a shared-service Offering is)
- [**10.9**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Each shared-service Offering explicitly selects one payment model: Percentage of Revenue, Fixed per Employee or Fixed Allocation. (Offerings & Composition, How a shared service is charged)

</details>

See also: [shared-service Offering](#g-shared-service-offering), [Shared Service Provider](#g-shared-service-provider), [consuming Node](#g-consuming-node), [payment model](#g-payment-model), [CA-SHRSVC](#g-ca-shrsvc)

### <a id="g-shared-service-provider"></a>Shared Service Provider

A Node that provides one or more shared-service Offerings.

<details>
<summary>Statement 10.2</summary>

- [**10.2**](08-offerings-and-composition.md#what-a-shared-service-offering-is) A Shared Service Provider is a Node that provides one or more shared-service Offerings. (Offerings & Composition, What a shared-service Offering is)

</details>

See also: [Node](#g-node), [shared-service Offering](#g-shared-service-offering), [Unit Type](#g-unit-type)

### <a id="g-shared-service-charge"></a>shared-service charge

The charge of a shared-service Offering for the period the Offering states. It is revenue on its Offering and Fixed Cost of its payer, and it preserves the identity of its consuming Node.

<details>
<summary>Statements 10.21, 10.13, 10.20</summary>

- [**10.21**](08-offerings-and-composition.md#who-pays-a-shared-service-charge) A shared-service charge is revenue on its Offering and Fixed Cost of its payer. (Offerings & Composition, Who pays a shared-service charge)
- [**10.13**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Each shared-service Offering states the period that its charge covers. (Offerings & Composition, How a shared service is charged)
- [**10.20**](08-offerings-and-composition.md#who-pays-a-shared-service-charge) A shared-service charge preserves the identity of its consuming Node. (Offerings & Composition, Who pays a shared-service charge)

</details>

See also: [shared-service Offering](#g-shared-service-offering), [payer](#g-payer), [consuming Node](#g-consuming-node), [Fixed Cost](#g-fixed-cost), [payment model](#g-payment-model)

### <a id="g-shared-service-offering"></a>shared-service Offering

An Offering through which a Node provides a service shared within the organization. It has no Offering Taxonomy Type, Offering Archetype, business equation, Billable Interface or Purchase. It explicitly selects one payment model.

<details>
<summary>Statements 10.1, 10.7, 10.8, 10.9</summary>

- [**10.1**](08-offerings-and-composition.md#what-a-shared-service-offering-is) A shared-service Offering is an Offering through which a Node provides a service shared within the organization. (Offerings & Composition, What a shared-service Offering is)
- [**10.7**](08-offerings-and-composition.md#what-a-shared-service-offering-is) A shared-service Offering has no Offering Taxonomy Type, Offering Archetype, business equation or Billable Interface. (Offerings & Composition, What a shared-service Offering is)
- [**10.8**](08-offerings-and-composition.md#what-a-shared-service-offering-is) A shared-service Offering has no Purchase. (Offerings & Composition, What a shared-service Offering is)
- [**10.9**](08-offerings-and-composition.md#how-a-shared-service-is-charged) Each shared-service Offering explicitly selects one payment model: Percentage of Revenue, Fixed per Employee or Fixed Allocation. (Offerings & Composition, How a shared service is charged)

</details>

See also: [Offering](#g-offering), [Node](#g-node), [Shared Service](#g-shared-service), [Shared Service Provider](#g-shared-service-provider), [payment model](#g-payment-model), [Offering Taxonomy Type](#g-offering-taxonomy-type), [Billable Interface](#g-billable-interface)

### <a id="g-signed"></a>Signed

A Contract state meaning that all the parties have agreed and the Contract is not yet Active. Only Revenue Splits and Investments pass through it; a Purchase is never Signed.

<details>
<summary>Statements 12.8, 12.13, 12.14, 12.12</summary>

- [**12.8**](09-contracts.md#the-states-of-a-contract) Signed means that all the parties have agreed and the Contract is not yet Active. (Contracts, The states of a Contract)
- [**12.13**](09-contracts.md#the-path-of-a-contract) A Revenue Split follows Draft → Signed → Active → Terminated. (Contracts, The path of a Contract)
- [**12.14**](09-contracts.md#the-path-of-a-contract) An Investment follows Draft → Signed → Active → Terminated. (Contracts, The path of a Contract)
- [**12.12**](09-contracts.md#the-path-of-a-contract) A Purchase is never Signed: its agreement and its activation are one moment. (Contracts, The path of a Contract)

</details>

See also: [Contract](#g-contract), [Revenue Split](#g-revenue-split), [Investment](#g-investment), [Purchase](#g-purchase)

### <a id="g-sla"></a>SLA

*Also: service level agreement*

A service level agreement (SLA) specifies service metrics, their levels and their measurement sources within a Billable Interface version.

<details>
<summary>Statement 9.8</summary>

- [**9.8**](08-offerings-and-composition.md#service-levels-and-measurements) A service level agreement (SLA) specifies service metrics, their levels and their measurement sources within a Billable Interface version. (Offerings & Composition, Service levels and Measurements)

</details>

See also: [Billable Interface](#g-billable-interface)

### <a id="g-standalone-revenue-split"></a>Standalone Revenue Split

*Also: Standalone*

A Revenue Split variant that is created manually. It may use default or Offering Wallet sources, may route to default or Offering Wallets or to external Nodes, and may be indefinite or time-bounded.

<details>
<summary>Statements 14.9, 14.8</summary>

- [**14.9**](09-contracts.md#the-three-revenue-split-variants) Standalone Revenue Split is created manually, may use default or Offering Wallet sources, may route to default or Offering Wallets or to external Nodes, and may be indefinite or time-bounded. (Contracts, The three Revenue Split variants)
- [**14.8**](09-contracts.md#the-three-revenue-split-variants) A Revenue Split has one of three variants: Standalone, Bundle Linked or Joint Venture. (Contracts, The three Revenue Split variants)

</details>

See also: [Revenue Split](#g-revenue-split), [default Wallet](#g-default-wallet), [Offering Wallet](#g-offering-wallet), [external Node](#g-external-node)

### <a id="g-substitutable"></a>Substitutable

A Relation type of the alternative plane. It is symmetric and serves the de-duplication of Offerings.

<details>
<summary>Statements 11.18, 11.4, 11.5</summary>

- [**11.18**](08-offerings-and-composition.md#relations-outside-the-structural-plane) Substitutable belongs to the alternative plane and is symmetric; it serves the de-duplication of Offerings. (Offerings & Composition, Relations outside the structural plane)
- [**11.4**](08-offerings-and-composition.md#what-a-relation-is) O2A defines exactly eight Relation types: Depends On, Composes Into, Instance Of, Aggregates, Substitutable, Complements, Replaces and Addresses. (Offerings & Composition, What a Relation is)
- [**11.5**](08-offerings-and-composition.md#what-a-relation-is) A plane groups Relation types by purpose. Each Relation type belongs to one of five planes: structural, alternative, commercial, lifecycle or demand. The type determines the plane. (Offerings & Composition, What a Relation is)

</details>

See also: [Relation type](#g-relation-type), [plane](#g-plane), [Offering](#g-offering)

### <a id="g-supporting"></a>Supporting

A Node archetype that describes Unit Types that provide enabling capabilities to other Nodes.

<details>
<summary>Statements 5.17, 5.15</summary>

- [**5.17**](07-nodes.md#the-five-node-archetypes) The Supporting Node archetype describes Unit Types that provide enabling capabilities to other Nodes. (Nodes, The five Node archetypes)
- [**5.15**](07-nodes.md#the-five-node-archetypes) The allowed node archetypes are Core, Supporting, Generic, Container and Unspecified. (Nodes, The five Node archetypes)

</details>

See also: [Node archetype](#g-node-archetype), [Unit Type](#g-unit-type), [Node](#g-node)

## T

### <a id="g-tag"></a>tag

A label. A payment, an Offering or a Contract can carry zero or more tags.

<details>
<summary>Statement 14.13</summary>

- [**14.13**](09-contracts.md#tags-and-where-they-come-from) A tag is a label; a payment, an Offering or a Contract can carry zero or more tags. (Contracts, Tags and where they come from)

</details>

See also: [payment](#g-payment), [Offering](#g-offering), [Contract](#g-contract), [tag filter](#g-tag-filter)

### <a id="g-tag-filter"></a>tag filter

A filter that lists tags and selects a payment when at least one payment tag exactly matches a tag listed in the filter.

<details>
<summary>Statement 14.21</summary>

- [**14.21**](09-contracts.md#selecting-revenue-for-a-split) A tag filter selects a payment when at least one payment tag exactly matches a tag listed in the filter. (Contracts, Selecting revenue for a split)

</details>

See also: [tag](#g-tag), [payment](#g-payment), [selection rule](#g-selection-rule)

### <a id="g-take"></a>take

The amount an intermediary keeps on transactions that it does not own.

<details>
<summary>Statement 9.39</summary>

- [**9.39**](08-offerings-and-composition.md#the-intermediation-family-and-referenced-transactions) A take is the amount an intermediary keeps on transactions that it does not own. (Offerings & Composition, The Intermediation family and referenced transactions)

</details>

See also: [intermediary](#g-intermediary)

### <a id="g-terminated"></a>Terminated

A Contract state that records completion or cancellation. It is the last state in the lifecycle of every Contract type.

<details>
<summary>Statements 12.9, 12.11, 12.13, 12.14, 12.2</summary>

- [**12.9**](09-contracts.md#the-states-of-a-contract) Active permits the concrete Contract’s applicable effects; Terminated records completion or cancellation. (Contracts, The states of a Contract)
- [**12.11**](09-contracts.md#the-path-of-a-contract) A Purchase follows Draft → Active → Terminated. (Contracts, The path of a Contract)
- [**12.13**](09-contracts.md#the-path-of-a-contract) A Revenue Split follows Draft → Signed → Active → Terminated. (Contracts, The path of a Contract)
- [**12.14**](09-contracts.md#the-path-of-a-contract) An Investment follows Draft → Signed → Active → Terminated. (Contracts, The path of a Contract)
- [**12.2**](09-contracts.md#what-a-contract-is) O2A recognizes exactly these Contract types: Purchase, Revenue Split and Investment. (Contracts, What a Contract is)

</details>

See also: [Contract](#g-contract), [lifecycle state](#g-lifecycle-state), [Purchase](#g-purchase), [Revenue Split](#g-revenue-split)

### <a id="g-tiered-usage"></a>Tiered usage

A business equation of the Metered usage family that applies each pricing band's rate to the units within that band, then applies the excess rate above the last band.

<details>
<summary>Statements 9.21, 9.19</summary>

- [**9.21**](08-offerings-and-composition.md#the-metered-usage-family) Tiered usage applies each pricing band's rate to the units within that band, then applies the excess rate above the last band. (Offerings & Composition, The Metered usage family)
- [**9.19**](08-offerings-and-composition.md#the-metered-usage-family) In the Metered usage family the buyer pays for each unit; its equations are Unit based, Tiered usage and Volume usage. (Offerings & Composition, The Metered usage family)

</details>

See also: [Metered usage](#g-metered-usage), [business equation](#g-business-equation), [family](#g-family)

### <a id="g-time-and-materials"></a>Time and materials

A business equation of the Work and delivery family that adds the amount for hours at each role's agreed rate to material costs with the agreed markup.

<details>
<summary>Statements 9.34, 9.33</summary>

- [**9.34**](08-offerings-and-composition.md#the-work-and-delivery-family) Time and materials adds the amount for hours at each role's agreed rate to material costs with the agreed markup. (Offerings & Composition, The Work and delivery family)
- [**9.33**](08-offerings-and-composition.md#the-work-and-delivery-family) In the Work and delivery family the buyer pays for effort, a scope or an outcome; its equations are Time and materials, Fixed price per scope and Outcome based. (Offerings & Composition, The Work and delivery family)

</details>

See also: [business equation](#g-business-equation), [Work and delivery](#g-work-and-delivery), [markup](#g-markup)

### <a id="g-total-cogs"></a>total COGS

The total COGS of an Offering is its Offering COGS plus the General COGS allocated to it.

<details>
<summary>Statement 19.21</summary>

- [**19.21**](10-payments-equity-and-results.md#revenue-and-margins-of-an-offering) The total COGS of an Offering is its Offering COGS plus the General COGS allocated to it. (Payments, equity and results, Revenue and margins of an Offering)

</details>

See also: [Offering COGS](#g-offering-cogs), [General COGS](#g-general-cogs), [COGS](#g-cogs), [Offering](#g-offering)

### <a id="g-transaction-fee"></a>Transaction fee

A business equation of the Intermediation family that multiplies the fee per transaction by the number of referenced transactions.

<details>
<summary>Statements 9.43, 9.38</summary>

- [**9.43**](08-offerings-and-composition.md#transaction-fee-and-percentage-take) Transaction fee multiplies the fee per transaction by the number of referenced transactions. (Offerings & Composition, Transaction fee and Percentage take)
- [**9.38**](08-offerings-and-composition.md#the-intermediation-family-and-referenced-transactions) In the Intermediation family the buyer pays for the settlement of a flow; its equations are Transaction fee and Percentage take. (Offerings & Composition, The Intermediation family and referenced transactions)

</details>

See also: [business equation](#g-business-equation), [Intermediation](#g-intermediation), [referenced transaction](#g-referenced-transaction)

### <a id="g-two-part-tariff"></a>Two part tariff

A business equation of the Hybrid family that adds a fixed fee to a unit rate multiplied by usage. Only the fixed fee uses the covered-day proportion.

<details>
<summary>Statements 9.29, 9.28</summary>

- [**9.29**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) Two part tariff adds a fixed fee to a unit rate multiplied by usage. Only the fixed fee uses the covered-day proportion. (Offerings & Composition, The Access per period and Hybrid families)
- [**9.28**](08-offerings-and-composition.md#the-access-per-period-and-hybrid-families) In the Hybrid family the buyer pays for access plus each unit; its equation is Two part tariff. (Offerings & Composition, The Access per period and Hybrid families)

</details>

See also: [business equation](#g-business-equation), [Hybrid](#g-hybrid), [family](#g-family)

## U

### <a id="g-unallocated-residual"></a>unallocated residual

*Also: residual*

The amount left after allocating a selected payment. It remains at the source collection point or, in an integral split, at the collection point where the revenue arrived.

<details>
<summary>Statements 14.25, 14.6, 14.33</summary>

- [**14.25**](09-contracts.md#selecting-revenue-for-a-split) An excluded payment has not been allocated; an unallocated residual is the amount left after allocating a selected payment. (Contracts, Selecting revenue for a split)
- [**14.6**](09-contracts.md#what-a-revenue-split-is) An unallocated residual remains at the source collection point. (Contracts, What a Revenue Split is)
- [**14.33**](09-contracts.md#integral-splits-over-a-whole-node) In an integral split, an unallocated residual remains at the collection point where the revenue arrived. (Contracts, Integral splits over a whole Node)

</details>

See also: [payment](#g-payment), [collection point](#g-collection-point), [Revenue Split](#g-revenue-split), [integral split](#g-integral-split)

### <a id="g-unit-based"></a>Unit based

A business equation of the Metered usage family that multiplies the unit rate by the number of units.

<details>
<summary>Statements 9.20, 9.19</summary>

- [**9.20**](08-offerings-and-composition.md#the-metered-usage-family) Unit based multiplies the unit rate by the number of units. (Offerings & Composition, The Metered usage family)
- [**9.19**](08-offerings-and-composition.md#the-metered-usage-family) In the Metered usage family the buyer pays for each unit; its equations are Unit based, Tiered usage and Volume usage. (Offerings & Composition, The Metered usage family)

</details>

See also: [Metered usage](#g-metered-usage), [business equation](#g-business-equation), [family](#g-family)

### <a id="g-unit-of-account"></a>unit of account

The single unit in which all amounts in an organization are expressed.

<details>
<summary>Statement 17.1</summary>

- [**17.1**](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) All amounts in an organization are expressed in one unit of account (for example, a currency). (Payments, equity and results, Wallets and the unit of account)

</details>

See also: [organization](#g-organization)

### <a id="g-unit-type"></a>Unit Type

A Unit Type is a category of Nodes defined by an organization, with common rules for Nodes of that type. Each internal Node belongs to exactly one; an external Node has none.

<details>
<summary>Statements 5.1, 5.2, 5.4</summary>

- [**5.1**](07-nodes.md#what-a-unit-type-is) A Unit Type is a category of Nodes defined by an organization, with common rules for Nodes of that type. (Nodes, What a Unit Type is)
- [**5.2**](07-nodes.md#what-a-unit-type-is) Each internal Node belongs to exactly one Unit Type. (Nodes, What a Unit Type is)
- [**5.4**](07-nodes.md#what-a-unit-type-is) An external Node has no Unit Type. (Nodes, What a Unit Type is)

</details>

See also: [Node](#g-node), [organization](#g-organization), [Node archetype](#g-node-archetype), [CA-UNITYP](#g-ca-unityp), [internal Node](#g-internal-node), [external Node](#g-external-node)

### <a id="g-unspecified"></a>Unspecified

The Node archetype that is the explicit fallback when the Node archetype is not yet determined.

<details>
<summary>Statements 5.19, 5.15</summary>

- [**5.19**](07-nodes.md#the-five-node-archetypes) The Unspecified Node archetype is the explicit fallback when the Node archetype is not yet determined. (Nodes, The five Node archetypes)
- [**5.15**](07-nodes.md#the-five-node-archetypes) The allowed node archetypes are Core, Supporting, Generic, Container and Unspecified. (Nodes, The five Node archetypes)

</details>

See also: [Node archetype](#g-node-archetype), [Unit Type](#g-unit-type)

## V

### <a id="g-validated"></a>Validated

A configuration governance state: the Configuration Artifact has been confirmed and actively governs behavior.

<details>
<summary>Statements 3.12, 3.9</summary>

- [**3.12**](06-configuration.md#states-of-a-configuration-artifact) A Validated artifact has been confirmed and actively governs behavior. (Configuration, States of a Configuration Artifact)
- [**3.9**](06-configuration.md#states-of-a-configuration-artifact) The configuration governance state set is exactly Draft, Validated and Iterated. (Configuration, States of a Configuration Artifact)

</details>

See also: [configuration governance state](#g-configuration-governance-state), [Configuration Artifact](#g-configuration-artifact), [Draft](#g-draft), [Iterated](#g-iterated)

### <a id="g-volume-usage"></a>Volume usage

A business equation of the Metered usage family that selects the rate for the highest threshold reached by the total quantity and applies that rate to all units.

<details>
<summary>Statements 9.22, 9.19</summary>

- [**9.22**](08-offerings-and-composition.md#the-metered-usage-family) Volume usage selects the rate for the highest threshold reached by the total quantity and applies that rate to all units. (Offerings & Composition, The Metered usage family)
- [**9.19**](08-offerings-and-composition.md#the-metered-usage-family) In the Metered usage family the buyer pays for each unit; its equations are Unit based, Tiered usage and Volume usage. (Offerings & Composition, The Metered usage family)

</details>

See also: [Metered usage](#g-metered-usage), [business equation](#g-business-equation), [family](#g-family)

## W

### <a id="g-wallet"></a>Wallet

A Wallet is a balance container owned by an internal Node or, for a Bundle Wallet, the organization. It is a landing or source point for value flows.

<details>
<summary>Statement 17.2</summary>

- [**17.2**](10-payments-equity-and-results.md#wallets-and-the-unit-of-account) A Wallet is a balance container owned by an internal Node or, for a Bundle Wallet, the organization; it is a landing or source point for value flows. (Payments, equity and results, Wallets and the unit of account)

</details>

See also: [internal Node](#g-internal-node), [default Wallet](#g-default-wallet), [Offering Wallet](#g-offering-wallet), [Bundle Wallet](#g-bundle-wallet), [collection point](#g-collection-point), [organization](#g-organization)

### <a id="g-weighted"></a>Weighted

An allocation method that divides the general pool by a weight in basis points stated for each Active Offering of the Node. The weights total exactly 10,000 basis points.

<details>
<summary>Statements 19.19, 19.11</summary>

- [**19.19**](10-payments-equity-and-results.md#the-four-allocation-methods) Weighted divides the general pool by a weight in basis points stated for each Active Offering of the Node; the weights total exactly 10,000 basis points. (Payments, equity and results, The four allocation methods)
- [**19.11**](10-payments-equity-and-results.md#dividing-the-general-pool) O2A defines four allocation methods: Proportional to revenue, Equal split, Proportional to headcount and Weighted. (Payments, equity and results, Dividing the general pool)

</details>

See also: [allocation method](#g-allocation-method), [general pool](#g-general-pool), [basis point](#g-basis-point), [Active](#g-active)

### <a id="g-work-and-delivery"></a>Work and delivery

The family of business equations in which the buyer pays for effort, a scope or an outcome. Its equations are Time and materials, Fixed price per scope and Outcome based.

<details>
<summary>Statements 9.33, 9.17</summary>

- [**9.33**](08-offerings-and-composition.md#the-work-and-delivery-family) In the Work and delivery family the buyer pays for effort, a scope or an outcome; its equations are Time and materials, Fixed price per scope and Outcome based. (Offerings & Composition, The Work and delivery family)
- [**9.17**](08-offerings-and-composition.md#fourteen-equations-in-six-families) O2A defines exactly fourteen business equations, in six families. A family says what the buyer pays for. (Offerings & Composition, Fourteen equations in six families)

</details>

See also: [family](#g-family), [business equation](#g-business-equation), [buyer](#g-buyer), [Time and materials](#g-time-and-materials), [Fixed price per scope](#g-fixed-price-per-scope), [Outcome based](#g-outcome-based)
