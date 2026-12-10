# Offerings & Composition

An **Offering** is something a Node provides: a catalog item that can be bought, subscribed to or used.

- **Offerings** says what an Offering is, who owns it and how the organization classifies it.
- **Billable Interfaces** says where the price lives: an ordinary Offering holds no price, and each version of its Billable Interface publishes its business equation, terms, billing period and SLA. It then lists the fourteen business equations in their six families and what each Offering Archetype permits.
- **Shared services, the life of an Offering and external Offerings** says how shared services work inside the organization, which states an Offering goes through and how the organization records the terms of external Offerings.
- **Composition** first sets apart the *base dynamic* of buying inputs and reselling, which is not composition, then says how Offerings connect: the eight Relation types, the Bundle that sells several Offerings together at one price, composed cost and Need coverage.

Each block quotes its ratified statements and shows them on [the example case](12-the-example-company.md): the Booking Team's booking app, the Technology Department's data pipeline, the Human Resources Department's payroll service, a cloud provider that sells, and a hotel and a guesthouse that buy. The next page, Contracts, covers the agreements between Nodes, among them the Purchase through which a Node buys an Offering.

## Offerings

What an Offering is and who owns it: an internal Node, the organization for a Bundle, an external Node for an external Offering. A Bundle, defined in [What a Bundle is](08-offerings-and-composition.md#what-a-bundle-is), sells several Offerings together at one price. Then how the organization classifies Offerings with Offering Taxonomy Types. A *business equation* says how quantities, parameters and conditions determine the amount owed; Billable Interfaces defines it and reads the fourteen equations in six families.

### What an Offering is

- **8.1** An Offering is something a Node provides: a catalog item that can be bought, subscribed to or used.
- **8.2** An Offering has an owner.
- **8.3** An Offering can provide value to customers by addressing a Need.
- **8.4** An Offering may address no Need.

> **Example · The booking app and the data pipeline**
>
> The Booking Team provides the booking app, a catalog item that hotels can buy, and is its owner. An Addresses Relation connects the booking app to the Need "Take bookings online": by addressing that Need, it can provide value to hotels, its customers. The Technology Department owns the data pipeline, which the Booking Team buys. The data pipeline addresses no Need, and it is still an Offering.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-1.dark.svg">
<img src="figures/fb-offerings-1.svg" alt="Two Offerings, one Need" width="800">
</picture>

**Figure 30 · Two Offerings, one Need** · [Legend](13-how-to-read-the-figures.md)

Each Node on the left owns the Offering beside it. The booking app, a catalog item of the Booking Team, is linked by an Addresses Relation to the Need "Take bookings online", and through it gives value to hotels, its customers; the single arrowhead gives the direction. The hatched box marks the point of the block: the data pipeline of the Technology Department, which the Booking Team buys, addresses no Need and is still an Offering, so nothing stands to its right. The figure leaves out the Purchase behind the buy, prices, Offering Wallets and the other Relation types.

### Kinds of Offering and their owners

- **8.5** An Offering that is neither a Bundle nor an external Offering belongs to one eligible internal Node.
- **8.6** An external Offering is something an external Node provides to the organization. It belongs to that external Node.
- **8.7** An ordinary Offering is an Offering that is neither a shared-service Offering nor an external Offering.
- **8.8** External Nodes own no ordinary Offerings.
- **8.9** An Offering can carry a mark that it is intended for sale outside the organization.
- **8.10** The mark does not make the Offering an external Offering or its owner an external Node.

> **Example · An ordinary Offering and an external Offering**
>
> The booking app is not a Bundle, a shared-service Offering or an external Offering: it is an ordinary Offering, and it belongs to one internal Node, the Booking Team. It carries the mark that it is intended for sale outside the organization. The mark leaves it an ordinary Offering, and the Booking Team an internal Node. The cloud capacity is an external Offering: the cloud provider provides it to the organization, and it belongs to the cloud provider. The cloud provider owns no ordinary Offering.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-2.dark.svg">
<img src="figures/fb-offerings-2.svg" alt="Kinds of Offering and their owners" width="800">
</picture>

**Figure 31 · Kinds of Offering and their owners** · [Legend](13-how-to-read-the-figures.md)

The dashed frame is the organization. Inside it, the Booking Team, an internal Node, owns the booking app, an ordinary Offering. Outside it, the cloud provider, an external Node that owns no ordinary Offering, owns the cloud capacity, an external Offering. The plain line marked "provided to" shows the cloud capacity provided to the organization. The hatch marks the booking app: it carries the mark that it is intended for sale outside and stays an ordinary Offering. The figure leaves out Bundles, shared-service Offerings and any sale of the booking app.

### How Offerings are classified

- **8.11** An Offering Taxonomy Type is an organization's classification of Offerings.
- **8.12** Every ordinary Offering has one Offering Taxonomy Type and one selected business equation.
- **8.13** An Offering Taxonomy Type lists the Unit Types whose Nodes can sell Offerings of that type. Root's Unit Type need not be listed.
- **8.14** An Offering Archetype is an optional O2A classification that defines the permitted business equations and may suggest commercial defaults.
- **8.15** An Offering Archetype limits the permitted equations; its suggested default equation, Offering Units and SLA metrics remain optional.
- **8.16** An Offering Taxonomy Type may name one standard Offering Archetype.
- **8.17** Without an Offering Archetype, all fourteen business equations are admissible.

> **Example · Applications classifies the booking app**
>
> "Applications" is one of the organization's own Offering Taxonomy Types. It names the Offering Archetype Application, which limits the permitted equations to Per seat, Plan, Flat subscription and Cost pass through. It lists the Unit Type "App units" among those whose Nodes can sell Offerings of that type, so the Booking Team sells the booking app and the Reviews Team the review widget, while the Technology Department, a Node of "Platform units", can sell none of this type; "Corporate units", Root's Unit Type, need not be listed. The booking app has the Offering Taxonomy Type "Applications" and one selected business equation, Per seat. "Platform services" names no Offering Archetype, so all fourteen business equations are admissible for its Offerings, such as the data pipeline.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-13.dark.svg">
<img src="figures/fb-offerings-13.svg" alt="Two planes classify an Offering" width="800">
</picture>

**Figure 32 · Two planes classify an Offering** · [Legend](13-how-to-read-the-figures.md)

The dashed line divides two planes: above it, what the organization chooses; below it, what O2A defines. Applications lists the Unit Type "App units", whose Nodes sell Offerings of that type: the Booking Team the booking app, the Reviews Team the review widget. Applications names the Offering Archetype Application; Platform services, the type of the data pipeline, names none, so all 14 business equations are admissible. The hatched box is the set that Application permits; Per seat, the booking app's equation, is one of the four. The figure leaves out "Corporate units", which Applications need not list.

## Billable Interfaces

An ordinary Offering holds no price. Its price lives on a *Billable Interface*: a versioned definition that configures one business equation and its terms for one Offering, with a billing period and an SLA. This subsection covers service levels and Measurements, versions, the fourteen business equations in six families, each saying what the buyer pays for, and what each equation counts. It closes with how the equation of an Offering can change and how the Offering Archetypes of O2A limit the business equations.

### Prices on a Billable Interface

- **9.1** A business equation defines how quantities, parameters and conditions determine the amount owed for an Offering.
- **9.2** A Billable Interface is a versioned commercial definition that configures one business equation and its terms for one Offering.
- **9.3** Interface terms are the structured commercial values used by the business equation, such as rates, fees and pricing bands.
- **9.4** A billing period is the recurring interval for which a Billable Interface defines its charge.
- **9.5** A billing period is a month, quarter, half-year or year.
- **9.6** A Billable Interface maps its configured terms and one billing period's inputs to an amount.
- **9.7** An ordinary Offering contains no price, fee, rate, tier or SLA.

> **Example · Price of a seat**
>
> Version 1 of the booking app's Billable Interface says: Per seat, 10 euros per seat, the count taken at the end of the period, billing period one month. It carries one SLA metric, availability. With 100 seats at the end of a billing period, the published terms give 1,000 euros. Amounts are in euros, the organization's unit of account. The Offering Unit, seat, names what is counted. The Unit Type, "App units", classifies the Booking Team, as it does the Messaging Team and the Reviews Team.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-2.dark.svg">
<img src="figures/fig-2.svg" alt="How an amount is formed" width="800">
</picture>

**Figure 33 · How an amount is formed** · [Legend](13-how-to-read-the-figures.md)

The plain line marked "for" joins version 1 of the booking app's Billable Interface to its Offering, which contains no price; the version lists its equation, terms, billing period, Offering Unit and SLA. The Offering Unit, seat, belongs to the version: changing it requires a new version. The two plain lines marked "maps to" lead to the amount that the version and one period's inputs map to, and the hatched box is that amount, 1,000 euros for 100 seats. The figure leaves out the validity that the version also publishes.

### Service levels and Measurements

- **9.8** A service level agreement (SLA) specifies service metrics, their levels and their measurement sources within a Billable Interface version.
- **9.9** Oracle denotes an external information source, distinct from a person’s human attestation, and is the named evidence source for current SLA and outcome Measurements.
- **9.10** A Measurement is a recorded value from an Oracle.
- **9.11** A published Billable Interface of an ordinary Offering requires at least one SLA metric.

> **Example · Availability of the booking app**
>
> Version 1 of the booking app's Billable Interface carries one SLA metric, availability, with a level of 99.5 percent in each monthly billing period. As the measurement source of that metric, the version names an Oracle: an external uptime monitor, distinct from a person's own attestation. For March the Oracle gives 99.8 percent, and that value is recorded as a Measurement. The level sits on the published version, because the booking app itself contains no SLA, and without at least one SLA metric version 1 could not have been published.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-4.dark.svg">
<img src="figures/fb-offerings-4.svg" alt="An SLA metric and its Measurement" width="800">
</picture>

**Figure 34 · An SLA metric and its Measurement** · [Legend](13-how-to-read-the-figures.md)

The large frame is version 1 of the booking app's Billable Interface, published, with a billing period of one month. A line marked "for" joins it to the Offering, which itself contains no SLA. The hatched region is the SLA metric the version carries: availability, at a level of 99.5 percent in each billing period. A line marked "source" names its source, the Oracle, an external uptime monitor, and a line marked "gives" leads to the Measurement: the 99.8 percent for March. The figure leaves out what happens when a Measurement falls below the level, which the text leaves open.

### Versions of a Billable Interface

- **9.12** A Billable Interface version publishes its equation, terms, billing period, validity and SLA.
- **9.13** A published Billable Interface version is immutable.
- **9.14** A change of equation, Offering Unit, terms, billing period or SLA requires a new version.
- **9.15** At most one Billable Interface version is effective for new Contracts at a time.
- **9.16** A second simultaneous pricing option requires a separate Offering.

> **Example · Later version**
>
> A later version of the booking app's Billable Interface, version 2, says 12 euros per seat. Version 1 stays as it is. Suppose version 2 is now the version effective for new Contracts: version 1 is no longer effective for them. The change to 12 euros goes through version 2 because version 1, once published, cannot change, and each of the two versions publishes its own validity. If the Booking Team wanted a second price of the booking app at the same time, such as a yearly option, it would need a separate Offering, because at most one version is effective for new Contracts at a time.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-3.dark.svg">
<img src="figures/fig-3.svg" alt="Two versions of a Billable Interface" width="800">
</picture>

**Figure 35 · Two versions of a Billable Interface** · [Legend](13-how-to-read-the-figures.md)

The rail is time, left to right, and each version hangs where it is published: version 1, at 10 euros per seat, stays as published, and version 2 says 12 euros per seat. The hatch marks version 2, supposed effective for new Contracts as in the example; at most one version is effective for new Contracts at a time. The figure leaves out the validity each version publishes, which the text does not link to effectiveness, and any Purchase that already exists.

### Fourteen equations in six families

- **9.17** O2A defines exactly fourteen business equations, in six families. A family says what the buyer pays for.
- **9.18** A family groups equations and does not replace their formulas.

> **Example · The case in its families**
>
> The booking app uses Per seat, an equation of the Access per period family: the hotel pays for access to the app over the month. The data pipeline and the cloud capacity, an external Offering, both use Unit based, of the Metered usage family: the Booking Team pays for each run of the pipeline, at 5 euros, and for each hour of capacity, at 2 euros. These are two of the six families into which O2A sorts its fourteen business equations. A family groups equations and leaves their formulas as they are: the hotel's 800 euros still come from Per seat, 100 seats at its agreed 8 euros (the hotel's Purchase agrees 8 euros where version 1 publishes 10; see Activating and ending a Purchase, on the Contracts page). The payroll service is a shared-service Offering with no business equation, so it falls in no family.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-5.dark.svg">
<img src="figures/fb-offerings-5.svg" alt="The case in its families" width="800">
</picture>

**Figure 36 · The case in its families** · [Legend](13-how-to-read-the-figures.md)

Each Offering on the left is joined to the business equation it uses, and each large frame is a family, named by what the buyer pays for and how many equations it holds. The booking app's Per seat sits in Access per period; the data pipeline and the cloud capacity, an external Offering, share Unit based in Metered usage. The hatch marks Per seat, which still gives the hotel's 800 euros: 100 seats at the 8 euros its Purchase agrees. The payroll service has no business equation, so no family. The figure leaves out the other four families.

### The Metered usage family

- **9.19** In the Metered usage family the buyer pays for each unit; its equations are Unit based, Tiered usage and Volume usage.
- **9.20** Unit based multiplies the unit rate by the number of units.
- **9.21** Tiered usage applies each pricing band's rate to the units within that band, then applies the excess rate above the last band.
- **9.22** Volume usage selects the rate for the highest threshold reached by the total quantity and applies that rate to all units.

> **Example · Twenty runs, three equations**
>
> The data pipeline uses Unit based: 20 runs in a month at 5 euros a run give 100 euros. If its Billable Interface used Tiered usage, with 5 euros for each of the first 10 runs, 4 euros for each of the next 5 and an excess rate of 3 euros above 15 runs, the same 20 runs would give 50 + 20 + 15 = 85 euros. With Volume usage and a rate of 5 euros from the first run, 4 euros from 10 runs and 3 euros from 15 runs, the total of 20 reaches the 15-run threshold, so all 20 runs cost 3 euros: 60 euros. In each of the three equations the Booking Team pays for each run, the Offering Unit.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-6.dark.svg">
<img src="figures/fb-offerings-6.svg" alt="Twenty runs, three equations" width="800">
</picture>

**Figure 37 · Twenty runs, three equations** · [Legend](13-how-to-read-the-figures.md)

The three bars price the same 20 runs of the data pipeline, which the Booking Team buys. Each bar is cut where its rate changes. Unit based gives 100 euros. Tiered usage prices band 1, band 2 and the excess at their own rates: 50 + 20 + 15 = 85 euros. The hatched bar is Volume usage: 20 runs reach the 15-run threshold, so 3 euros applies to all 20 runs: 60 euros. The Tiered and Volume terms are supposed. The figure leaves out how a quantity exactly on a limit is priced, which the text leaves open.

### The Access per period and Hybrid families

- **9.23** In the Access per period family the buyer pays for access over the period; its equations are Flat subscription, Per seat, Plan and Parametric subscription.
- **9.24** Flat subscription charges a fixed fee for a billing period, reduced in proportion to the active days for a partial period.
- **9.25** Per seat multiplies the seat rate by the seat count. The terms select the peak, average or end-of-period count.
- **9.26** Plan charges the fee of each selected plan in proportion to the days spent on that plan during the billing period.
- **9.27** Parametric subscription adds a base amount to the sum of named parameter values multiplied by their coefficients. Only the base uses the covered-day proportion.
- **9.28** In the Hybrid family the buyer pays for access plus each unit; its equation is Two part tariff.
- **9.29** Two part tariff adds a fixed fee to a unit rate multiplied by usage. Only the fixed fee uses the covered-day proportion.

> **Example · Fifteen days of thirty**
>
> Three Purchases of the guesthouse become Active on 16 June, so each covers 15 days of June, a monthly billing period of 30 days. The Reviews Team's review widget uses Flat subscription at 300 euros a month and gives 150 euros. Reports, also of the Reviews Team, uses Plan: 5 days on a basic plan at 120 euros a month and 10 days on a full plan at 240 euros give 20 + 80 = 100 euros. The Technology Department's SMS alerts use Two part tariff, of the Hybrid family, with a fixed fee of 60 euros plus 1 euro per message: for 40 messages the guesthouse owes 30 + 40 = 70 euros, because only the fixed fee follows the covered days. For the widget and Reports the guesthouse pays for access over the period, and for the alerts it pays for access plus each message.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-7.dark.svg">
<img src="figures/fb-offerings-7.svg" alt="Fifteen days of thirty" width="800">
</picture>

**Figure 38 · Fifteen days of thirty** · [Legend](13-how-to-read-the-figures.md)

The ink rail is June, a billing period of 30 days. A square on the rail marks 16 June, when the guesthouse's three Purchases become Active, and the dashed lines frame the 15 active days. Each bar sits inside that window because it follows the covered days: the widget's fixed fee, the two plans of Reports, the fixed fee of the SMS alerts. The hatch marks the 40 messages, outside the window and paid whole: only the fixed fee of a Two part tariff follows the covered days. The text does not say how many days a billing period counts.

### The Cost based family and markup

- **9.30** In the Cost based family the buyer pays for the provider cost; its equation is Cost pass through.
- **9.31** A markup is a percentage of the cost it applies to: the marked-up cost is that cost plus that percentage of it.
- **9.32** Cost pass through charges the provider cost plus the agreed markup.

> **Example · Hosting at cost plus markup**
>
> The Booking Team sells the hotel a hosting Offering that uses Cost pass through, the equation of the Cost based family, where the buyer pays for the provider cost. In May that cost is the 100 euros the Booking Team pays the cloud provider for 50 hours of cloud capacity, under a second Purchase of its own, distinct from the Purchase behind the booking app, that states an Offering COGS reading naming the hosting Offering. The agreed markup is 10 percent of that cost, 10 euros, so the hotel owes 110 euros. The equation reads monetary amounts: the 100 euros of cost and the markup on them.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-8.dark.svg">
<img src="figures/fb-offerings-8.svg" alt="Cost pass through and markup" width="800">
</picture>

**Figure 39 · Cost pass through and markup** · [Legend](13-how-to-read-the-figures.md)

The bar is drawn to scale. Its long segment is the 100 euros of provider cost: what the Booking Team pays the cloud provider for 50 hours of cloud capacity in May. The hatched segment on its end is the markup, 10% of that cost, which makes 10 euros. A plain line ties cost plus markup to the hotel, which owes 110 euros under its Purchase of the Hosting Offering, and the bottom line writes out the same sum. The cost comes from a Purchase of its own, read as Offering COGS of the hosting Offering.

### The Work and delivery family

- **9.33** In the Work and delivery family the buyer pays for effort, a scope or an outcome; its equations are Time and materials, Fixed price per scope and Outcome based.
- **9.34** Time and materials adds the amount for hours at each role's agreed rate to material costs with the agreed markup.
- **9.35** Fixed price per scope multiplies each named scope price by the number of accepted scopes and adds the results.
- **9.36** Outcome based multiplies the price per defined outcome by the number of achieved outcomes.
- **9.37** For Outcome based, Measurements of the defined outcome are the evidence of the number of achieved outcomes.

> **Example · Effort, scopes and outcomes for the hotel**
>
> The Technology Department sells the hotel three Offerings of the Work and delivery family, each through its own Purchase. For setup advice, at Time and materials, the hotel owes 12 hours at the senior role's agreed rate of 80 euros, 960 euros, plus 200 euros of materials with the agreed 10 percent markup, 220 euros: 1,180 euros in all. For the data migration, at Fixed price per scope, each of two named scopes priced at 1,500 euros is accepted in the month as a Reached Milestone of the Purchase; the acceptances move no money by themselves, and the month counts two accepted scopes, so its amount is 3,000 euros. For room connection, at Outcome based, the defined outcome is a room connected to the booking app, at 50 euros each, and Measurements from an Oracle, an external monitoring service, give 24 connected rooms: 1,200 euros.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-9.dark.svg">
<img src="figures/fb-offerings-9.svg" alt="Effort, scope or outcome" width="800">
</picture>

**Figure 40 · Effort, scope or outcome** · [Legend](13-how-to-read-the-figures.md)

Three columns, one for each equation of the Work and delivery family. Each shows what the hotel pays for, the Offering with its equation, the count the equation multiplies, the arithmetic and the amount. Time and materials: 12 × 80 = 960 for hours and 200 + 10% = 220 for materials, 1,180 euros. Fixed price per scope: 2 × 1,500, 3,000 euros. Outcome based: 24 × 50, 1,200 euros. The hatch marks the Measurements from an Oracle, which give the achieved outcomes and appear only in the last column. The seller, the Technology Department, is left out.

### The Intermediation family and referenced transactions

- **9.38** In the Intermediation family the buyer pays for the settlement of a flow; its equations are Transaction fee and Percentage take.
- **9.39** A take is the amount an intermediary keeps on transactions that it does not own.
- **9.40** Each referenced transaction names its buyer, the buyer's Purchase of the intermediary Offering, the seller Offering and the amount of the transaction.
- **9.41** A referenced transaction requires an Aggregates Relation from the seller Offering to the intermediary Offering that holds when the transaction occurs.
- **9.42** For Transaction fee and Percentage take, a referenced transaction is counted only once and belongs to the buyer's Purchase.

> **Example · A transaction through Add-on market**
>
> The Booking Team owns Add-on market, an Offering priced with an equation of the Intermediation family, where the buyer pays for the settlement of a flow. From 1 May an Aggregates Relation points from the Technology Department's data pipeline, the seller Offering, to Add-on market, so the Booking Team is an intermediary, and what it keeps on these transactions, which it does not own, is a take. On 12 May the hotel gets 60 data pipeline runs through Add-on market, and the referenced transaction names the hotel as buyer, the hotel's Purchase of Add-on market, the data pipeline as seller Offering and the amount of 300 euros. The Relation holds on that day, as a referenced transaction requires, and the transaction is counted only once, on the hotel's Purchase. On 20 May a second referenced transaction, 200 euros from the guesthouse, belongs to the guesthouse's own Purchase of Add-on market.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-10.dark.svg">
<img src="figures/fb-offerings-10.svg" alt="A transaction through Add-on market" width="800">
</picture>

**Figure 41 · A transaction through Add-on market** · [Legend](13-how-to-read-the-figures.md)

The thin arrow on top is the Aggregates Relation from the seller Offering, the data pipeline of the Technology Department, to the intermediary Offering, Add-on market, held by the Booking Team. It holds from 1 May. Each buyer has its own Purchase of Add-on market, and each referenced transaction belongs to its buyer's Purchase, where it is counted once. The hatch marks the hotel's transaction of 12 May, 300 euros for 60 runs, which names the data pipeline as seller Offering. The figure leaves out the Intermediation equation and the amount of the take.

### Transaction fee and Percentage take

- **9.43** Transaction fee multiplies the fee per transaction by the number of referenced transactions.
- **9.44** Percentage take applies an agreed percentage to the sum of referenced transaction amounts.
- **9.45** For Percentage take, the terms specify whether the take is added to the buyer amount or deducted from seller receipts.
- **9.46** For Percentage take, a take added to the buyer amount means the buyer pays the seller amounts plus the take; a take deducted from seller receipts reduces what the sellers receive.
- **9.47** For Transaction fee and Percentage take, only the take is revenue of the intermediary.
- **9.48** The seller amounts pass through into the buyer's cost and are never revenue of the intermediary.
- **9.49** A supplier invoice in bulk, without transaction data for each buyer, is a resale and computes no take: the reseller records the supplier cost and the sale of its own Offering.

> **Example · The take added or deducted**
>
> Add-on market uses Percentage take at 10 percent: in May its referenced transactions are the hotel's 300 euros on 12 May and the guesthouse's 200 euros on 20 May, so the take is 50 euros. If the terms add the take to the buyer amount, the hotel pays 330 euros, the guesthouse 220, and the Technology Department receives the full 500. If the terms deduct it from seller receipts, the buyers pay 300 and 200 euros and the Technology Department receives 450. Either way only the 50 euros are revenue of the Booking Team, the intermediary, and they count in its revenue for May; the 500 euros of seller amounts pass through into the buyers' cost. A bulk invoice from the cloud provider for the hosting the Booking Team resells, without transaction data for each buyer, is a resale and computes no take: the Booking Team records the supplier cost and the sale of its own hosting Offering.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-11.dark.svg">
<img src="figures/fb-offerings-11.svg" alt="The take added or deducted" width="800">
</picture>

**Figure 42 · The take added or deducted** · [Legend](13-how-to-read-the-figures.md)

The two dashed frames show the two terms a Percentage take can state for Add-on market in May. Added to the buyer amount, the hotel and the guesthouse pay 330 and 220 euros; deducted from seller receipts, they pay 300 and 200. Lines start with a dot at the buyers: the seller amount goes down to the Technology Department, 500 euros or 450, and the take of 50 euros goes to the hatched box, the only revenue of the Booking Team, which owns Add-on market. The text leaves open how the seller amount reaches the Technology Department.

### What each equation counts

- **9.50** The Offering Unit names what is counted, such as an hour, a seat or a call.
- **9.51** Unit based, Tiered usage, Volume usage, Two part tariff, Per seat, Time and materials and Transaction fee require an explicit Offering Unit.
- **9.52** Fixed price per scope names its scopes; Outcome based defines its outcome; Parametric subscription names its parameters.
- **9.53** Flat subscription and Plan use days for partial periods; Percentage take and Cost pass through read monetary amounts.
- **9.54** Offering Unit names what the equation counts and must remain distinct from Unit Type, which classifies Nodes.

> **Example · Seats, runs and Unit Types**
>
> The booking app uses Per seat and the data pipeline Unit based, and both equations require an explicit Offering Unit: the seat for the booking app, the run for the data pipeline. Their owners belong to Unit Types: the Booking Team to "App units", which also covers the Messaging Team and the Reviews Team, and the Technology Department to "Platform units". The cloud capacity counts hours, and its owner, the cloud provider, is an external Node with no Unit Type. The seat, the run and the hour name what is counted, while "App units" and "Platform units" classify Nodes. The data migration at Fixed price per scope names its scopes, and the hosting Offering at Cost pass through reads monetary amounts.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-12.dark.svg">
<img src="figures/fb-offerings-12.svg" alt="What each equation counts" width="800">
</picture>

**Figure 43 · What each equation counts** · [Legend](13-how-to-read-the-figures.md)

Each row reads from left to right: an owner Node with its Unit Type, the Offering it owns with its equation, and the Offering Unit that equation counts. The hatch marks the Offering Unit column (seat, run, hour). Per seat and Unit based require an explicit unit, which names what the equation counts, while the Unit Type classifies the owner Node; the cloud provider, an external Node, has none. The bottom box shows two equations that read something other than a unit: the data migration names its scopes, and the hosting Offering reads monetary amounts.

### The equation of an Offering

- **9.55** An Offering Taxonomy Type chooses one default business equation within its admissible set.
- **9.56** An ordinary Offering starts with its Offering Taxonomy Type's default equation.
- **9.57** An ordinary Offering can change its equation only within the permitted set; each change records the date, previous equation, new equation, reason and actor.
- **9.58** An Offering Taxonomy Type default change does not rewrite existing Offerings or existing Contracts.

> **Example · The booking app changes its equation**
>
> The booking app has the Offering Taxonomy Type "Applications", whose default equation is Per seat, so it starts with Per seat. "Applications" names the Offering Archetype Application, which permits Per seat, Plan, Flat subscription and Cost pass through. On 1 June 2027 the booking app changes to Flat subscription on version 3 of its Billable Interface, and the change records the date, the previous equation Per seat, the new equation Flat subscription, the reason "hotels asked for one fixed monthly price" and the actor, the unit lead of the Booking Team. A change to Unit based is not possible, because Application does not permit it. The review widget, of the same type "Applications", started with Per seat, the default of its type, and moved to Flat subscription on version 2 of its Billable Interface before its first sale; the change is recorded in the same way. When "Applications" later makes Plan its default, the booking app keeps Flat subscription and no existing Contract is rewritten.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-17.dark.svg">
<img src="figures/fb-offerings-17.svg" alt="The equation of an Offering" width="800">
</picture>

**Figure 44 · The equation of an Offering** · [Legend](13-how-to-read-the-figures.md)

Time runs left to right on the rail. The booking app starts with Per seat, the default of its Offering Taxonomy Type "Applications", and on 1 June 2027 changes to Flat subscription. The change record keeps the date, the reason, the two equations and the actor, the unit lead of the Booking Team. "Applications" names the Offering Archetype Application, which permits four equations. Later "Applications" makes Plan its default, and the dashed stub shows that the new default does not reach the Offering. The hatch marks the booking app that keeps Flat subscription.

### What each Offering Archetype permits

- **9.59** Professional service permits Time and materials, Fixed price per scope, Flat subscription and Outcome based. Its suggested default is Time and materials.
- **9.60** Managed service permits Flat subscription, Per seat, Outcome based, Two part tariff and Unit based. Its suggested default is Flat subscription.
- **9.61** Infrastructure capacity permits Unit based, Tiered usage, Volume usage, Cost pass through and Two part tariff. Its suggested default is Unit based.
- **9.62** Building block permits Unit based, Per seat and Tiered usage. Its suggested default is Unit based.
- **9.63** Enabling platform permits Per seat, Two part tariff, Parametric subscription, Plan and Unit based. Its suggested default is Per seat.
- **9.64** Application permits Per seat, Plan, Flat subscription and Cost pass through. Its suggested default is Per seat.
- **9.65** API token metered permits Unit based, Tiered usage, Volume usage and Two part tariff. Its suggested default is Unit based.
- **9.66** Data product permits Flat subscription, Per seat, Unit based and Plan. Its suggested default is Flat subscription.
- **9.67** Broker marketplace permits Percentage take and Transaction fee. Its suggested default is Percentage take.

> **Example · Two rows of the archetype table**
>
> The booking app's Offering Taxonomy Type, "Applications", names the Offering Archetype Application. Application permits Per seat, Plan, Flat subscription and Cost pass through, and suggests Per seat as its default. The booking app uses Per seat, at 10 euros per seat in version 1 of its Billable Interface, and can change its equation only within these four. The cloud capacity names the Offering Archetype Infrastructure capacity, which permits Unit based, Tiered usage, Volume usage, Cost pass through and Two part tariff, and suggests Unit based. The cloud capacity uses Unit based, at 2 euros per hour.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-14.dark.svg">
<img src="figures/fb-offerings-14.svg" alt="What each Offering Archetype permits" width="800">
</picture>

**Figure 45 · What each Offering Archetype permits** · [Legend](13-how-to-read-the-figures.md)

Each row puts an Offering on the left and an Offering Archetype on the right. The strip under a row lists the equations that archetype permits, and DEFAULT sits next to its suggested default. The line marked USES joins the Offering to the one equation it uses, beside the rate its Billable Interface publishes, because the Offering holds no price. The booking app names Application through its Offering Taxonomy Type, "Applications". The cloud capacity, an external Offering, has no taxonomy type and names Infrastructure capacity itself. The hatched strip holds the four equations the booking app can switch between.

## Shared services, the life of an Offering and external Offerings

How a Node provides a service shared within the organization, how its charge is set and who pays it, then the four states of an Offering. The subsection closes with the terms of external Offerings, which the organization records as their external Node offers them.

### What a shared-service Offering is

- **10.1** A shared-service Offering is an Offering through which a Node provides a service shared within the organization.
- **10.2** A Shared Service Provider is a Node that provides one or more shared-service Offerings.
- **10.3** Each Unit Type explicitly states whether its Nodes may provide shared services.
- **10.4** A Shared Service Provider's Unit Type must permit shared-service provision.
- **10.5** An external Node provides no shared services.
- **10.6** The consuming Node is the Node that uses the shared-service Offering.
- **10.7** A shared-service Offering has no Offering Taxonomy Type, Offering Archetype, business equation or Billable Interface.
- **10.8** A shared-service Offering has no Purchase.

> **Example · The payroll service and the legal desk**
>
> The Unit Type "Shared service units" states that its Nodes may provide shared services, and "App units" states that its Nodes may not. The Human Resources Department and the Legal Department are Nodes of "Shared service units": the Human Resources Department provides the payroll service and the Legal Department the legal desk, each within the organization as a shared-service Offering, so each is a Shared Service Provider. The Booking Team uses the payroll service and is its consuming Node; the payroll service has no Purchase. It also has no Offering Taxonomy Type, Offering Archetype, business equation or Billable Interface. The same holds for the legal desk, whose consuming Node is the Technology Department. The cloud provider, an external Node, provides no shared service.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-22.dark.svg">
<img src="figures/fb-offerings-22.svg" alt="What a shared-service Offering is" width="800">
</picture>

**Figure 46 · What a shared-service Offering is** · [Legend](13-how-to-read-the-figures.md)

The Unit Type "Shared service units" permits shared services. Its two Nodes, the Human Resources Department and the Legal Department, each provide a shared-service Offering within the organization, so each is a Shared Service Provider. The payroll service serves the Booking Team and the legal desk the Technology Department, their consuming Nodes. The hatched panel marks the point: neither Offering has what an ordinary Offering has, such as a Purchase, an Offering Archetype or a Billable Interface. The cloud provider, an external Node, provides no shared service. The figure leaves out the payment model.

### How a shared service is charged

- **10.9** Each shared-service Offering explicitly selects one payment model: Percentage of Revenue, Fixed per Employee or Fixed Allocation.
- **10.10** Percentage of Revenue applies the Offering's selected percentage to the consuming Node's revenue.
- **10.11** Fixed per Employee multiplies the Offering's amount per employee by the consuming Node's employee headcount.
- **10.12** Fixed Allocation charges the Offering's fixed amount.
- **10.13** Each shared-service Offering states the period that its charge covers.
- **10.14** The selected payment model uses its matching parameter; the other payment parameters do not apply.
- **10.15** CA-SHRSVC supplies optional parameter defaults; it never selects a payment model implicitly.
- **10.16** An explicit Offering parameter takes precedence over its matching CA-SHRSVC default; an omitted parameter requires that default or an explicit value.

> **Example · One month of payroll, three ways**
>
> The payroll service explicitly selects Fixed per Employee and states that its charge covers one month: 10 euros per employee times the 5 employees of the Booking Team, its consuming Node, give 50 euros for the month. The 10 euros are stated on the payroll service itself, so they take precedence over any CA-SHRSVC default. Had CA-SHRSVC set 8 euros, the payroll service would still charge 10 euros per employee; had the payroll service omitted the amount, the default would apply. Had it selected Percentage of Revenue at 5 percent, the Booking Team's revenue of 800 euros for the month would give 40 euros. Had it selected Fixed Allocation at 60 euros, the charge would be 60 euros, whatever the Booking Team's revenue or headcount. Only the parameter of the selected model applies; the parameters of the other two do not.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-m5.dark.svg">
<img src="figures/fb-m5.svg" alt="One month of payroll, three ways" width="800">
</picture>

**Figure 47 · One month of payroll, three ways** · [Legend](13-how-to-read-the-figures.md)

The payroll service, a shared-service Offering whose charge covers one month, selects one payment model (the blue line). The Booking Team, its consuming Node, supplies the basis: headcount for Fixed per Employee, the selected model, and revenue only for Percentage of Revenue, which is not selected (dashed line). The hatch marks the selected model: 10 euros per employee times 5 employees, 50 euros for the month. The dashed boxes are the two models it did not select, with what each would charge. The dashed CA-SHRSVC box is an optional default, and the explicit 10 euros take precedence.

### Who pays a shared-service charge

- **10.17** Each consuming Node has a configured payer, independent of the payment model: the same Node, its Parent or Root.
- **10.18** An external Node pays no shared services.
- **10.19** The consuming Node still supplies the revenue or headcount basis when its Parent or Root pays.
- **10.20** A shared-service charge preserves the identity of its consuming Node.
- **10.21** A shared-service charge is revenue on its Offering and Fixed Cost of its payer.
- **10.22** Ordinary Revenue Split rules apply to the shared-service Offering's collection point.

> **Example · Root pays for the Technology Department**
>
> The Technology Department uses the payroll service and has 8 employees; its configured payer is Root. For one month the charge is 80 euros: the Technology Department supplies the headcount and stays the consuming Node named on the charge, while the head office pays. The 80 euros are revenue of the payroll service and a Fixed Cost of the head office. A Standalone Revenue Split with the payroll service's Offering Wallet as its source applies to them under the ordinary rules. Its parties are two Nodes: the Human Resources Department, which owns the payroll service and its Offering Wallet, and the head office. At 1,000 basis points (10%), 8 euros go to the head office's default Wallet and 72 stay at the source. The hotel, an external Node, pays no shared service.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-25.dark.svg">
<img src="figures/fb-offerings-25.svg" alt="Who pays a shared-service charge" width="800">
</picture>

**Figure 48 · Who pays a shared-service charge** · [Legend](13-how-to-read-the-figures.md)

The Technology Department is the consuming Node, and its line to the charge carries the headcount basis: 8 employees at 10 euros each. The fork shows the three possible payers. The dashed branches with hollow dots, the same Node and its Parent, are not configured; the solid branch, Root, leads to the head office, which pays the 80 euros as a Fixed Cost. The hatched box is the charge, which still names the Technology Department. The same 80 euros are revenue on the payroll service's Offering Wallet, where a Standalone Revenue Split routes 8 euros to the head office.

### The life of an Offering

- **10.23** Offering states are Draft, Active, Deprecated and Retired.
- **10.24** An Offering is created in Draft.
- **10.25** Only a Draft Offering can become Active.
- **10.26** An ordinary Offering can become Active only if it is still valid against its Offering Taxonomy Type, the Unit Type of its owner and its business equation.
- **10.27** An Offering other than a shared-service Offering can become Active only with a published Billable Interface version.
- **10.28** Only Active Offerings accept new Purchases, including Bundles.
- **10.29** Deprecation or retirement preserves existing Billable Interface versions and existing Contracts.

> **Example · The life of the booking app**
>
> The Booking Team creates the booking app in Draft. It can become Active only from Draft, and only once version 1 of its Billable Interface is published, at 10 euros per seat. It must also still be valid against its Offering Taxonomy Type, "Applications", the Unit Type of its owner, "App units", and its business equation, Per seat. Then it becomes Active, and while it is Active a new Purchase of it can begin, as the hotel's does.
>
> Later the booking app is Retired, and no new Purchase of it begins. The hotel's Purchase and the existing versions of the Billable Interface stay.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-m4.dark.svg">
<img src="figures/fb-m4.svg" alt="The life of an Offering" width="800">
</picture>

**Figure 49 · The life of an Offering** · [Legend](13-how-to-read-the-figures.md)

The top row shows the four states of the booking app, which the Booking Team creates in Draft. The only line with an arrowhead, marked "becomes", runs from Draft to Active. The box below shows what Active asks of an ordinary Offering: a published version 1 of the Billable Interface, and validity against its Offering Taxonomy Type, the Unit Type of its owner and its business equation. The hatch marks Active, the only state that accepts new Purchases. The lines under Deprecated and Retired lead to what stays: the hotel's Purchase and the existing Billable Interface versions.

### External Offerings and their terms

- **10.30** The organization records the terms of an external Offering as its external Node offers them.
- **10.31** An external Offering publishes its price on Billable Interface versions, like an ordinary Offering. An SLA is optional.
- **10.32** An external Offering names one Offering Archetype and uses one business equation that the archetype permits.
- **10.33** An external Offering has no Offering Taxonomy Type.

> **Example · The cloud provider's terms, recorded**
>
> The cloud provider offers cloud capacity, an external Offering that names the Offering Archetype Infrastructure capacity and uses Unit based, an equation the archetype permits. It has no Offering Taxonomy Type. The organization records version 1 of its Billable Interface as the cloud provider offers it: Unit based, 2 euros per hour, the Offering Unit hour, billing period one month, and no SLA. When the cloud provider raises the price to 2.50 euros per hour, the organization records version 2, which changes only the price, and version 1 stays as it was.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-21.dark.svg">
<img src="figures/fb-offerings-21.svg" alt="External terms, recorded as offered" width="800">
</picture>

**Figure 50 · External terms, recorded as offered** · [Legend](13-how-to-read-the-figures.md)

The cloud provider, an external Node, owns cloud capacity, an external Offering that names the Offering Archetype Infrastructure capacity and uses Unit based, one of the five equations it permits. A dashed slot shows it has no Offering Taxonomy Type. Two lines marked "has" lead to the terms the organization records as the provider offers them: Billable Interface version 1 at 2 euros per hour, and version 2 at 2.50 euros after the price rise. The hatch marks version 2; on the rail version 1 stays as it was. The text leaves open which version a running Purchase reads.

## Composition

This subsection starts from the *base dynamic*, which O2A keeps apart from composition: a Node buys Offerings as inputs through Purchases and resells at its own price. Then the Relations of an Offering: eight types in five planes, the two senses of Depends On and the connections an Offering Taxonomy Type admits. Then the Bundle and how its revenue is divided, how Relations and components change over time, composed cost beside realized cost, and Need coverage.

### Buying inputs and reselling

- **11.1** Buying Offerings as inputs and reselling at an authored price is the base O2A dynamic, not composition.
- **11.2** The base dynamic uses Purchase contracts, costs tagged as COGS and the reseller's own price.

> **Example · The data pipeline bought as an input**
>
> The Booking Team buys the data pipeline from the Technology Department through a Purchase: 20 runs at 5 euros, 100 euros in a billing period. The Purchase states that the Booking Team reads this cost as Offering COGS, naming the booking app. The Booking Team sets the price of the booking app itself: 10 euros per seat on version 1 of its Billable Interface. Buying an input and selling at its own price is the base dynamic, and no Bundle takes part in it.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-12.dark.svg">
<img src="figures/fb-composition-12.svg" alt="Buying an input, reselling at its own price" width="800">
</picture>

**Figure 51 · Buying an input, reselling at its own price** · [Legend](13-how-to-read-the-figures.md)

The top row is the Purchase: the Booking Team buys the Technology Department's data pipeline, 20 runs at 5 euros. The line with a dot carries the cost, 100 euros read as Offering COGS on the booking app. The hatched box is the point: the Booking Team, which owns the booking app, sets its own price on version 1 of the Billable Interface, 10 euros per seat, because the Offering holds no price. No line joins cost to price, and the dashed box shows that no Bundle takes part. The payment's path to the seller's Wallet is left out.

### What a Relation is

- **11.3** A Relation connects an Offering to an Offering in a specified direction and with a specified type, except Addresses, which connects an Offering to a Need category.
- **11.4** O2A defines exactly eight Relation types: Depends On, Composes Into, Instance Of, Aggregates, Substitutable, Complements, Replaces and Addresses.
- **11.5** A plane groups Relation types by purpose. Each Relation type belongs to one of five planes: structural, alternative, commercial, lifecycle or demand. The type determines the plane.

> **Example · Two Relations of the booking app**
>
> A Relation of type Depends On points from the booking app to the data pipeline, the Offering the booking app depends on. Its type places it in the structural plane. A Relation of type Addresses connects the booking app to the Need "Take bookings online", and its type places it in the demand plane. Of the eight Relation types, only Addresses ends on a Need category, as this one does.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-2.dark.svg">
<img src="figures/fb-composition-2.svg" alt="Eight Relation types, five planes" width="800">
</picture>

**Figure 52 · Eight Relation types, five planes** · [Legend](13-how-to-read-the-figures.md)

Each row is one of the eight Relation types, grouped by plane, with the end it starts from and the end it points to; the double arrowhead marks Substitutable, the one symmetric type. The last column is the example: the booking app depends on the data pipeline and addresses the Need "Take bookings online". The hatched row is Addresses, the only type that ends on a Need category. Replaces has a direction, but the text names neither end, so both read Offering. The senses of Depends On and the dates a Relation holds are left out.

### The structural plane

- **11.6** Depends On, Composes Into, Instance Of and Aggregates belong to the structural plane.
- **11.7** A Depends On Relation points from an Offering to an Offering it depends on.
- **11.8** A Composes Into Relation points from a component Offering to the Bundle it belongs to.
- **11.9** An Instance Of Relation points from an Offering to the platform Offering of which it is one instance. Its multiplicity states among how many instances the cost of the platform is divided.
- **11.10** An Aggregates Relation points from a seller Offering to the Offering of an intermediary.
- **11.11** The Node that owns the Offering at the target end of an Aggregates Relation is an intermediary.

> **Example · One Relation of each structural type**
>
> Among its structural Relations, the booking app has one of each type; take one of each. A Depends On Relation points from it to the data pipeline, and a Composes Into Relation points from it to the Hotel suite, the Bundle it belongs to (see [What a Bundle is](08-offerings-and-composition.md#what-a-bundle-is)). An Instance Of Relation points from it to the app platform, an Offering of the Technology Department, with multiplicity 4: the cost of the app platform is divided among four instances. An Aggregates Relation points from it to the app marketplace, another Offering of the Technology Department, so the Technology Department is an intermediary.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-3.dark.svg">
<img src="figures/fb-composition-3.svg" alt="The structural plane" width="800">
</picture>

**Figure 53 · The structural plane** · [Legend](13-how-to-read-the-figures.md)

The booking app (hatched), an Offering of the Booking Team, is the source of one Relation of each structural type. Each arrow ends in a thin arrowhead at its target, with the Relation type written on it. Depends On goes to the data pipeline. Composes Into goes to the Hotel suite, the Bundle that belongs to the organization. Instance Of goes to the app platform, with multiplicity 4. Aggregates goes to the app marketplace, which makes the Technology Department an intermediary. The figure leaves out the sense of Depends On and how the app platform's cost is divided.

### Two senses of Depends On

- **11.12** A Depends On Relation has one of two senses: encapsulated or prerequisite.
- **11.13** An encapsulated dependency is invisible to the buyer and priced inside the dependent Offering: the price of the Offering it depends on is a cost of the dependent Offering.
- **11.14** In a prerequisite dependency, the buyer must already have the Offering depended on: the buyer buys both Offerings, each from its own seller, and the prices add up.
- **11.15** A prerequisite can be marked required. The mark affects only the activation of the dependent Offering.
- **11.16** An Offering cannot become Active while one of its required prerequisites is not Active.
- **11.17** Only a Depends On Relation has a sense, and only an Instance Of Relation has a multiplicity.

> **Example · The app depends on the data pipeline**
>
> The booking app depends on the data pipeline in the encapsulated sense. In its Purchase of the booking app, the hotel buys only the booking app and never sees the data pipeline inside it, whose 100 euros for 20 runs are a cost of the booking app. The channel manager, an Offering of the Technology Department priced at 200 euros, depends on the booking app in the prerequisite sense: the hotel must already have the booking app and pays 800 euros for it and 200 for the channel manager, each to its own seller, 1,000 euros in all. The prerequisite is marked required, so the channel manager cannot become Active while the booking app is not Active, and the mark changes nothing else.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-depends-on.dark.svg">
<img src="figures/fig-depends-on.svg" alt="Two senses of Depends On" width="800">
</picture>

**Figure 54 · Two senses of Depends On** · [Legend](13-how-to-read-the-figures.md)

Lines with a dot carry the hotel's money to the seller of each Offering. On the left, the hotel buys and sees only the Booking app; the Data pipeline sits inside it, and its 100 euros are a cost of the Booking app. On the right, the hotel buys both from their own sellers: 800 and 200 euros make 1,000. The plain line joins the Channel manager to the Booking app, its required prerequisite, and the mark touches only the Channel manager's activation. The hatched box is the Offering depended on in the encapsulated sense. Composed cost stays open.

### Relations outside the structural plane

- **11.18** Substitutable belongs to the alternative plane and is symmetric; it serves the de-duplication of Offerings.
- **11.19** Complements belongs to the commercial plane: it points from an Offering to another Offering that it makes more useful when a buyer has both. By itself it creates no Bundle.
- **11.20** Replaces belongs to the lifecycle plane: it records that one Offering is the successor of another. By itself it changes the state of no Offering.
- **11.21** Addresses belongs to the demand plane. It is the only link between an Offering and a Need.

> **Example · One Relation in each other plane**
>
> The data pipeline and the sync service, an Offering of the Booking Team that does the same work, are joined by a Substitutable Relation in the alternative plane; it is symmetric and serves to de-duplicate the two. A Complements Relation from the channel manager to the booking app belongs to the commercial plane. A Replaces Relation in the lifecycle plane records booking app pro as the successor of the booking app, and by itself it changes no state: the booking app stays Active and booking app pro stays Draft. An Addresses Relation in the demand plane connects the booking app to the Need "Take bookings online", the only kind of link between an Offering and a Need.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-5.dark.svg">
<img src="figures/fb-composition-5.svg" alt="One Relation in each other plane" width="800">
</picture>

**Figure 55 · One Relation in each other plane** · [Legend](13-how-to-read-the-figures.md)

Each line is one Relation, with its type beside it and its plane below in capitals. Substitutable joins the data pipeline and the sync service with a plain line because it is symmetric. The other three end in a thin arrowhead: the channel manager complements the booking app, booking app pro replaces it, and the booking app addresses a Need. The booking app stays Active and booking app pro stays Draft, since Replaces changes no state. The hatch marks the Need "Take bookings online", the only end that is not an Offering. The structural plane and coverage are left out.

### Connections in the Offering taxonomy

- **11.22** An Offering Taxonomy Type can declare the connections its Offerings admit. Each declaration names a Relation type; it may also name the Offering Taxonomy Type at the other end, the sense of a Depends On Relation and whether the connection is required.
- **11.23** The Offering taxonomy of an organization is its Offering Taxonomy Types with their admitted connections.
- **11.24** The declarations are defaults and constraints for a kind of Offering; the Relations of each Offering state the facts.

> **Example · An admitted connection and its fact**
>
> The Offering Taxonomy Type "Applications" declares, among the connections its Offerings admit, a Depends On Relation, in the encapsulated sense, to an Offering of type "Platform services". The declaration is a default and a constraint for every Offering of type "Applications". The fact is the Relation of one Offering: the booking app, of type "Applications", depends in the encapsulated sense on the data pipeline, of type "Platform services". The two types, with this admitted connection, are part of the organization's Offering taxonomy.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-16.dark.svg">
<img src="figures/fb-offerings-16.svg" alt="Connections in the Offering taxonomy" width="800">
</picture>

**Figure 56 · Connections in the Offering taxonomy** · [Legend](13-how-to-read-the-figures.md)

The left column is the organization's Offering taxonomy. The type Applications has an admitted connection: a Depends On in the encapsulated sense, which names the type Platform services as its other end. The right column holds the facts: the booking app, of type Applications, has a Relation of that kind to the data pipeline, of type Platform services; the arrowhead shows its direction. The hatch marks the admitted connection, a default and a constraint for every Offering of type Applications. The dashed lines pair each declaration with what it governs. Whether the connection is required stays open.

### What a Bundle is

- **11.25** A Bundle is an Offering and inherits the general Offering model.
- **11.26** A Bundle is a flat composition of at least two Offerings sold together as one unit.
- **11.27** A Bundle can be a component of another Bundle.
- **11.28** A Bundle has one Offering Taxonomy Type and one business equation and publishes its own pricing and SLA on its Billable Interface.
- **11.29** A Bundle belongs to the organization.
- **11.30** Root sells a Bundle on the organization’s behalf.
- **11.31** Root may sell an organization-owned Bundle for the organization even when Root is a Container.
- **11.32** An external Offering cannot be a component of a Bundle.

> **Example · The Hotel suite**
>
> The Hotel suite is a Bundle, an Offering made of two internal Offerings sold together as one unit: the booking app and the data pipeline. It belongs to the organization, and the head office sells it as Root even though its Unit Type, "Corporate units", selects the Container Node archetype. The Hotel suite has its own Offering Taxonomy Type, "Suites", and one business equation, Flat subscription: its Billable Interface publishes 1,000 euros a month and one SLA metric, availability. The cloud capacity cannot be a third component, because it is an external Offering. The Hotel suite is flat: its components are sold together, in one sale and at one price. A Bundle can itself be a component of another Bundle: the organization could sell the Hotel suite and the Guest suite together as a third Bundle.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-1.dark.svg">
<img src="figures/fb-composition-1.svg" alt="What a Bundle is" width="800">
</picture>

**Figure 57 · What a Bundle is** · [Legend](13-how-to-read-the-figures.md)

The large box is the Bundle, the Hotel suite, an Offering of the organization made of two internal components, the booking app and the data pipeline. The head office sells it as Root, even though its Unit Type, "Corporate units", selects the Container archetype. The Bundle has its own Offering Taxonomy Type, Suites, and one business equation, Flat subscription; the hatched region is its own Billable Interface, one price of 1,000 euros a month and one SLA metric, availability. The cloud capacity, an external Offering, stays outside because it cannot be a component.

### The bundle Offering Archetype

- **11.33** O2A defines a tenth Offering Archetype, the bundle Offering Archetype. It limits no equation: it permits all fourteen business equations and suggests no default equation.
- **11.34** The bundle Offering Archetype can classify a Bundle, or an Offering that one Node assembles from Offerings it buys and prices itself, as in the base dynamic.
- **11.35** The bundle Offering Archetype creates no Bundle behavior. Bundle behavior comes only from composition.
- **11.36** The Offering Taxonomy Type of a Bundle need not name the bundle Offering Archetype.

> **Example · An assembled Offering that is no Bundle**
>
> The Booking Team buys the data pipeline from the Technology Department through a second Purchase, distinct from the one whose Offering COGS reading names the booking app; this one states an Offering COGS reading naming the hotel data pack. It also buys cloud capacity from the cloud provider through a Purchase of its own, which states an Offering COGS reading naming the hotel data pack, and assembles both into its own Offering, the hotel data pack, at a price it sets: 300 euros a month. The Offering Taxonomy Type of the hotel data pack, "Packages", names the bundle Offering Archetype, which permits all fourteen equations and suggests none. The hotel data pack belongs to the Booking Team and no Offering composes into it, so it is no Bundle: the archetype gives it no Bundle behavior. The Hotel suite is a Bundle through composition, and its type, "Suites", does not name the bundle Offering Archetype.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-offerings-15.dark.svg">
<img src="figures/fb-offerings-15.svg" alt="The bundle Offering Archetype" width="800">
</picture>

**Figure 58 · The bundle Offering Archetype** · [Legend](13-how-to-read-the-figures.md)

On the left, the Booking Team buys the data pipeline from the Technology Department and cloud capacity from the cloud provider through two Purchases, and assembles them into its own Offering, the hotel data pack, at a price it sets. Its type, Packages, names the bundle Offering Archetype, which permits all fourteen equations and suggests none; the pack stays an Offering. The hatch marks the Hotel suite, a Bundle whose behavior comes only from composition; its type, Suites, names no archetype (the dashed slot). The figure leaves out the Offerings composed into the Hotel suite.

### Selling a Bundle and dividing revenue

- **11.37** A Bundle sells its components together at one price and collects the revenue.
- **11.38** Every component of a Bundle is required and the components activate together, so the buyer buys all of them or none.
- **11.39** The revenue of a Bundle is divided among its components on the gross amount, through the Bundle’s Revenue Split.
- **11.40** The part of a Bundle's revenue that its Revenue Split leaves unallocated is revenue of Root, read on the Bundle's own line in Root's P&L.

> **Example · The Hotel suite is sold**
>
> The hotel buys the Hotel suite from the head office at one price, 1,000 euros a month; both components are required and activate together, so the hotel buys both or neither. The 1,000 euros land on the Bundle Wallet. The Bundle's Revenue Split divides the gross amount: 7,000 basis points, 700 euros, to the booking app's Offering Wallet and 2,000 basis points, 200 euros, to the data pipeline's. Each Offering reads its amount as shared revenue, which counts in its own margin. The 100 euros left unallocated stay in the Bundle Wallet as revenue of Root, on the Hotel suite's own line in the head office's P&L.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-bundle.dark.svg">
<img src="figures/fig-bundle.svg" alt="Selling a Bundle" width="800">
</picture>

**Figure 59 · Selling a Bundle** · [Legend](13-how-to-read-the-figures.md)

The large box is the Bundle, the Hotel suite, which the head office sells. Its required components are the Booking Team's booking app and the Technology Department's data pipeline, so the hotel, an external Node, buys both or none. It pays one price, 1,000 euros a month, onto the Bundle Wallet. The Bundle's Revenue Split divides that gross amount: 700 euros to the booking app's Offering Wallet, 200 to the data pipeline's. The hatched region is the 100 euros left unallocated, which stay in the Bundle Wallet as revenue of Root. The Billable Interface is left out.

### Relations over time

- **11.41** A Relation holds from its start date, inclusive, until its end date, exclusive. Without an end date, it holds from its start date onward.
- **11.42** Retirement preserves a Relation as readable history rather than deleting it.
- **11.43** Structural Relations that hold at the same time must form no cycle.

> **Example · A Relation in time**
>
> The Depends On Relation from the booking app to the data pipeline has start date 1 January 2027 and end date 1 July 2027: it holds on 1 January and on 30 June, and no longer on 1 July. After it ends, the Relation is retired, and retirement keeps it as readable history that still shows the booking app depended on the data pipeline in the first half of 2027. A Depends On Relation from the data pipeline to the booking app starting on 1 March 2027 is not admitted. From 1 March to 1 July both would hold and form a cycle.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-6.dark.svg">
<img src="figures/fb-composition-6.svg" alt="A Relation in time" width="800">
</picture>

**Figure 60 · A Relation in time** · [Legend](13-how-to-read-the-figures.md)

Time runs left to right on the ink rail. The top row is the Depends On Relation from the booking app to the data pipeline. Its filled tick marks the start date, 1 January 2027, included; its hollow circle marks the end date, 1 July 2027, excluded, so it holds on 30 June and is then readable history. The lower row is the proposed Depends On the other way, from 1 March with no end date. The hatch marks 1 March to 1 July: both would hold and form a cycle, so the proposed Relation is not admitted.

### Changes in a Bundle's components

- **11.44** A component leaves a Bundle when its Composes Into Relation to the Bundle ends. From that day the Bundle's Revenue Split stops routing to that component.
- **11.45** The share of a component that has left stays in the Bundle Wallet as revenue of Root until the allocation changes. The other components keep their shares.
- **11.46** A Bundle that is not Retired becomes Deprecated when one of its components becomes Deprecated or Retired.

> **Example · A component leaves the Guest suite**
>
> The Guest suite is a Bundle of three Offerings, the channel manager, the guest messaging app and the review tracker; of each 600 euros it collects, its Revenue Split routes 300 (5,000 basis points), 150 (2,500) and 90 (1,500), and 60 stay unallocated. On 1 April 2027 the Composes Into Relation of the review tracker ends, and from that day the split routes nothing to it. Its 90 euros stay in the Bundle Wallet as revenue of Root until the allocation changes, so Root reads 150 of each 600, while the channel manager and the guest messaging app keep their 300 and 150. On 1 June 2027 the guest messaging app becomes Deprecated, and the Guest suite, which is not Retired, becomes Deprecated too.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-9.dark.svg">
<img src="figures/fb-composition-9.svg" alt="A component leaves the Guest suite" width="800">
</picture>

**Figure 61 · A component leaves the Guest suite** · [Legend](13-how-to-read-the-figures.md)

Time runs left to right on the ink rail. Each lane shows what the Guest suite's Revenue Split routes of 600 euros; the bottom lane is Root. On 1 April 2027 the review tracker's Composes Into Relation ends (hollow circle). The hatch marks the point: its 90 euros join the 60 unallocated, so 150 euros stay in the Bundle Wallet, and the other two components keep their 300 and 150. On 1 June 2027 the guest messaging app becomes Deprecated, and a plain line carries that state up to the Guest suite. Later changes of allocation are left out.

### How composed cost is calculated

- **11.47** Composed cost is calculated from the applicable Relations, published component Billable Interfaces and supplied inputs.
- **11.48** Composed cost counts three kinds of component of an Offering: an Offering it depends on in the encapsulated sense, an Offering that composes into it, and the platform of which it is an instance.
- **11.49** Each component contributes the amount that its own published Billable Interface gives for the period with the inputs supplied for it; a platform contributes that amount divided by the multiplicity.
- **11.50** Composed cost adds the direct components only: the published price of a component already includes its own dependencies.
- **11.51** A Depends On Relation in the prerequisite sense, an Aggregates Relation and every Relation outside the structural plane never enter composed cost.
- **11.52** An internal Offering can depend on an external Offering. When that dependency is encapsulated, the published price of the external Offering enters composed cost.

> **Example · The composed cost of the booking app**
>
> For January 2027 the booking app has three direct components, each read at its published price with the inputs supplied for it. The data pipeline, an internal encapsulated dependency, gives 20 runs at 5 euros, 100 euros; the cloud capacity, an external Offering it depends on in the encapsulated sense, gives 50 hours at 2 euros, 100 euros; the app platform, of which the booking app is one instance with multiplicity 4, gives 400 euros divided by 4, 100 euros. The composed cost is 300 euros, and whatever the data pipeline itself depends on is already inside its 5 euros a run. The login service, a prerequisite of the booking app, and the app marketplace, reached through Aggregates, add nothing.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-10.dark.svg">
<img src="figures/fb-composition-10.svg" alt="How composed cost is calculated" width="800">
</picture>

**Figure 62 · How composed cost is calculated** · [Legend](13-how-to-read-the-figures.md)

The booking app sits at the top, for January 2027. Two encapsulated Depends On links go to the data pipeline, an internal Offering, and to the cloud capacity, an external Offering; an Instance Of link goes to the app platform. Each component shows the inputs supplied that month at its published price. An orange dot and a chevron carry each 100 euros into the hatched region, the composed cost of 300 euros. The dashed boxes, the login service and the app marketplace, add nothing. The figure leaves out what the data pipeline depends on.

### Composed cost and realized cost

- **11.53** Composed cost reads published default terms.
- **11.54** Realized cost is the cost that an internal buyer reads from the payments under a Purchase.
- **11.55** Neither composed cost nor realized cost replaces the other.

> **Example · Two costs compared**
>
> For the booking app in January 2027, composed cost counts the data pipeline at its published default term, 5 euros a run: 100 euros for 20 runs. Suppose that the Booking Team's Purchase of the data pipeline had agreed its own rate of 4 euros a run. Realized cost reads the payments the Booking Team made that month under that Purchase: 80 euros for the same 20 runs. That Purchase states an Offering COGS reading naming the booking app, as in the example company, so the 80 euros are a realized cost of the booking app. Both readings hold for the same Offering and the same month, and neither replaces the other.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-11.dark.svg">
<img src="figures/fb-composition-11.svg" alt="Composed cost and realized cost" width="800">
</picture>

**Figure 63 · Composed cost and realized cost** · [Legend](13-how-to-read-the-figures.md)

The dashed frame holds one Offering and one month, the booking app in January 2027. Both columns read the same 20 runs of the data pipeline. On the left, composed cost reads the published default term, 5 euros a run. On the right, realized cost reads the payments under the Booking Team's Purchase, from the orange dot to the chevron; the Purchase agreed 4 euros a run, a supposition of the example. The hatch holds both readings, 100 euros and 80 euros, with no line between them, because neither replaces the other. Other components are left out.

### Need coverage

- **11.56** Coverage is a derived reading of Addresses Relations and Need categories in CA-CUSNED.
- **11.57** Coverage requires the governing Need categories, historical Addresses Relations and the reading time t.
- **11.58** Coverage is binary for each Need: at least one addressing Offering at t, or none.
- **11.59** A coverage result lists every current organization Need, including all uncovered Needs.
- **11.60** A Retired Offering with a valid Addresses Relation still covers its Need, and the result shows Retired.
- **11.61** An external Offering does not count in Need coverage.

> **Example · Customer type, Need, coverage**
>
> The configuration holds a Customer type, "Hotels", and two Needs: "Take bookings online" and "Plan staff shifts". An Addresses Relation connects the booking app to the first Need. Coverage lists both Needs: the first covered, the second uncovered.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-composition-7.dark.svg">
<img src="figures/fb-composition-7.svg" alt="Need coverage at t" width="800">
</picture>

**Figure 64 · Need coverage at t** · [Legend](13-how-to-read-the-figures.md)

Coverage is a derived reading. It takes the Need categories of CA-CUSNED, the Addresses Relations with their history and a reading time t, and lists every current Need with a binary result. The hatched row is "Plan staff shifts": no Offering addresses it, so the result lists it as uncovered, while the booking app covers "Take bookings online". Below, a later reading with the booking app Retired still lists that Need as covered. The dashed row stands for every other current Need, which the example leaves open. The cloud capacity, an external Offering, never counts.
