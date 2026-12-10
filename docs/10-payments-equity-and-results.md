# Payments, equity and results

This page covers the money and the equity of an organization, and the results read from them. O2A does not dictate how these values are kept: an organization can keep them in an event ledger or in any other bookkeeping system. That choice belongs to its implementation and stays outside O2A, which prescribes no storage engine. O2A names only the basic quantities of accounting and commerce that its objects need, and says which values are recorded and which are derived.

The page has four subsections.

- **Wallets and costs** covers Wallets and the single unit of account, then the three kinds of cost.
- **Payments** covers payments under a Purchase, with external parties, in a manual sale and as Direct Transfers.
- **Reading a P&L** covers what a P&L shows and how it reads these values.
- **Equity** covers the Cap Table and how its equity changes.

The examples use [the example company](12-the-example-company.md), which presents who is who and the numbers. The Reading aids follow.

## Wallets and costs

Where value sits and what it costs: Wallets and the single unit of account, then the three kinds of cost and how a cost is recorded or passed to another Node.

### Wallets and the unit of account

- **17.1** All amounts in an organization are expressed in one unit of account (for example, a currency).
- **17.2** A Wallet is a balance container owned by an internal Node or, for a Bundle Wallet, the organization; it is a landing or source point for value flows.
- **17.3** A payment is a recorded amount that leaves a Wallet, lands on a Wallet, or both.
- **17.4** Every internal Node has exactly one default Wallet; every Offering except an external Offering has exactly one matching Offering Wallet.
- **17.5** An Offering Wallet belongs to the owner of its Offering.
- **17.6** A Bundle Wallet is the Offering Wallet of a Bundle.
- **17.7** O2A tracks no Wallet for an external Node.
- **17.8** A Wallet may have a negative balance; overdraft does not imply credit, interest or a P&L cost.

> **Example · Wallets**
>
> Among the case's Wallets are these seven: the default Wallets of the head office, the Booking Team, the Technology Department and the Human Resources Department; the Offering Wallets of the booking app, the data pipeline and the payroll service. No Wallet is tracked for the hotel or the cloud provider.
>
> Suppose the head office's default Wallet holds 1,500 euros when the head office's Investment in the Booking Team releases its disbursement of 2,000 euros from that Wallet: the balance becomes minus 500 euros. A negative balance is allowed, and the overdraft implies no credit, no interest and no P&L cost for the head office.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-1.dark.svg">
<img src="figures/fb-money-1.svg" alt="Seven Wallets, none outside" width="800">
</picture>

**Figure 88 · Seven Wallets, none outside** · [Legend](13-how-to-read-the-figures.md)

The dashed frame is the organization. Each internal Node has a default Wallet, and each of its Offerings has an Offering Wallet in its row. The hatch holds seven of the Wallets O2A tracks in the example: four default Wallets and three Offering Wallets. The Wallets of the other Nodes are left out. The open dashed slot below is a Bundle Wallet, one for each Bundle, such as the Hotel suite. The hotel and the cloud provider are external Nodes with no tracked Wallet. All amounts are in euros. Overdraft and flows between Wallets are left out.

### Three kinds of cost

- **17.9** COGS means cost of goods sold. O2A distinguishes Offering COGS from General COGS.
- **17.10** Offering COGS is a cost recorded for one Offering and counts in that Offering’s P&L.
- **17.11** General COGS is a cost of goods sold that a Node records without a target Offering. It goes into the Node’s general pool.
- **17.12** Fixed Cost records a real fixed cost of a Node. It can be attributed to one of that Node's own Offerings.
- **17.13** General COGS is never also counted as a Fixed Cost.
- **17.14** A cost marked as CAPEX stays a Fixed Cost, Offering COGS or General COGS.

> **Example · Three costs of the Booking Team**
>
> The Booking Team records two costs of goods sold directly. The translation of the booking app is recorded for the booking app: it is Offering COGS. A testing tool is recorded with no target Offering: it is General COGS. A support tool is a Fixed Cost of the Booking Team, attributed to the booking app.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-3.dark.svg">
<img src="figures/fb-money-3.svg" alt="Three kinds of cost" width="800">
</picture>

**Figure 89 · Three kinds of cost** · [Legend](13-how-to-read-the-figures.md)

Each row is one kind of cost of the Booking Team, with where it counts on the right. The translation is recorded for the booking app: Offering COGS, counted in that Offering's P&L. The testing tool names no Offering: General COGS, which goes into the Node's general pool, marked by the hatch; it is never also a Fixed Cost. The support tool is a Fixed Cost, and the dashed path shows that it can be attributed to the booking app. The figure shows no amounts and leaves out how the pool is divided.

### Recording and passing a cost

- **17.15** A Node can record a cost directly, without a Purchase, such as payroll, rent, tooling or overhead.
- **17.16** A recorded cost stays with the Node that recorded it.
- **17.17** A Node passes a cost to another Node only through a sale, which the seller reads as revenue and an internal buyer reads as a cost.
- **17.18** CAPEX means capital expenditure.
- **17.19** An internal Node can mark as CAPEX a cost it records directly or the cost it reads as the buyer of a Purchase.
- **17.20** A CAPEX mark can state the number of years over which the marked cost is depreciated.
- **17.21** O2A defines no way to depreciate a cost marked as CAPEX; an implementation can set one.
- **17.22** When an implementation depreciates a cost marked as CAPEX, a P&L reads only the parts that fall in its period, and the parts add up to the whole cost.

> **Example · The rent stays with the head office**
>
> The head office records its rent of 1,000 euros a month directly, as a Fixed Cost, without a Purchase. The 1,000 euros stay a cost of the head office. For the Booking Team to bear part of the May rent, the head office sells to it: a manual sale of 300 euros in May, which lands on the head office's default Wallet. The head office reads the 300 euros as revenue, and the Booking Team reads them as a cost. No default reading applies to a manual sale, so it records the Booking Team's reading: a Fixed Cost.

> **Example · A server of the Technology Department**
>
> On 1 April 2027 the Technology Department records the 3,600 euros of a new server directly, as a Fixed Cost, and marks the cost as CAPEX. The mark states that the cost is depreciated over three years. The 3,600 euros stay a cost of the Technology Department, and they stay a Fixed Cost. O2A defines no way to depreciate the cost. An implementation could depreciate it in 36 monthly parts of 100 euros: the Technology Department's P&L for April 2027 would then read only 100 euros of the cost and its P&L for the year 2027 would read 900 euros. The 36 parts add up to 3,600 euros.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-4.dark.svg">
<img src="figures/fb-money-4.svg" alt="The rent stays with the head office" width="800">
</picture>

**Figure 90 · The rent stays with the head office** · [Legend](13-how-to-read-the-figures.md)

The dashed frames are the head office and the Booking Team. The head office records its May rent of 1,000 euros as a Fixed Cost with no Purchase, and no line leaves that box: the cost stays with the head office. The hatched box is the only crossing, a manual sale of 300 euros, paid onto the head office's default Wallet. Its two plain lines, named revenue and cost, are its readings: revenue of the head office, and a Fixed Cost of the Booking Team, as a manual sale has no default reading. The figure leaves out which Wallet pays.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-4-2.dark.svg">
<img src="figures/fb-money-4-2.svg" alt="A CAPEX mark on a cost" width="800">
</picture>

**Figure 91 · A CAPEX mark on a cost** · [Legend](13-how-to-read-the-figures.md)

The dashed line divides what O2A defines from what an implementation sets. On 1 April 2027 the Technology Department records a server directly, a Fixed Cost of 3,600 euros. The hatched box is its CAPEX mark: depreciated over three years. Below, the cost stays a Fixed Cost. The dashed boxes are supposed: 36 monthly parts of 100 euros. By O2A's rule, each P&L reads only the parts in its period, 100 euros for April 2027 and 900 for 2027, and the parts add up to the cost. The figure leaves out a cost read by the buyer of a Purchase.

## Payments

How payments land and how they are read: under a Purchase, with external parties, in a manual sale, and as Direct Transfers, which stay outside the P&L.

### Payments under a Purchase

- **18.1** A payment under a Purchase of an ordinary Offering lands on that Offering's Offering Wallet.
- **18.2** A payment under a Purchase is recorded once. An internal seller reads it as revenue and an internal buyer reads it as a cost.
- **18.3** A Purchase can state how its buyer reads the cost: as a Fixed Cost, as Offering COGS or as General COGS. Without a statement the cost is a Fixed Cost.
- **18.4** In a Purchase, a Fixed Cost reading may name one Offering of the buyer, an Offering COGS reading names exactly one and a General COGS reading names none.
- **18.5** The Offering that takes the cost belongs to the buyer and is distinct from the Offering sold.
- **18.6** Each payment under a Purchase records the cost reading that applies when it is made; a later change to the Purchase does not rewrite that reading.
- **18.7** Each payment under a Purchase records the CAPEX mark that applies when it is made; a later change to the Purchase does not rewrite it.

> **Example · The data pipeline bought by the Booking Team**
>
> The Booking Team buys the data pipeline from the Technology Department through a Purchase, and for 20 runs at 5 euros a run it pays 100 euros. The payment lands on the data pipeline's Offering Wallet, which belongs to the Technology Department, and it is recorded once: the Technology Department reads it as revenue and the Booking Team reads it as a cost. The Purchase states an Offering COGS reading that names the booking app, an Offering of the Booking Team distinct from the data pipeline; without that statement the 100 euros would be a Fixed Cost. If the Purchase later changes its reading to General COGS, this payment keeps its Offering COGS reading.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-purchase.dark.svg">
<img src="figures/fig-purchase.svg" alt="One payment, two readings" width="800">
</picture>

**Figure 92 · One payment, two readings** · [Legend](13-how-to-read-the-figures.md)

The top row is the Purchase: the Booking Team buys the data pipeline, which the Technology Department owns, and the Purchase states the cost reading. Lines follow the money from the buyer to the data pipeline's Offering Wallet, which belongs to the seller. The hatched box is the one payment of 100 euros, recorded once. Its two plain lines lead to Offering COGS of the Booking Team and to revenue of the Technology Department. The dashed box holds the other cost readings; Fixed Cost applies when the Purchase states none. The figure leaves out the buyer's Wallet.

### Payments with external parties

- **18.8** A payment to an external Node leaves the tracked Wallets, and a payment from an external Node enters them.
- **18.9** An external Offering has no Wallet. A payment for it leaves a Wallet of the internal buyer.
- **18.10** A payment for an external Offering is a cost of the internal buyer. It is not revenue of the organization.
- **18.11** An external Offering has no P&L reading of its own; the buyer's P&L reads the payments made for it.
- **18.12** When a cost comes from an agreement with an external party, an internal Node can buy an external Offering through a Purchase. The cost then names its seller and its terms. A cost from an external party is recorded once: directly or through a Purchase.
- **18.13** A contribution of an external party is paid once: by a cost recorded directly, through a Purchase or through a Revenue Split.

> **Example · Cloud capacity from a provider**
>
> The Booking Team buys cloud capacity, an external Offering of the cloud provider, through a Purchase, and the cost names its seller and its terms: Unit based, 2 euros per hour. For 50 hours in a billing period, 100 euros leave a Wallet of the Booking Team for the cloud provider, an external Node, and so leave the tracked Wallets. The cloud capacity has no Wallet. The 100 euros are a cost of the Booking Team, recorded once through the Purchase with no direct record beside it, and they are not revenue of the organization. The hotel's payments for the booking app go the other way and enter the tracked Wallets.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-6.dark.svg">
<img src="figures/fb-money-6.svg" alt="Payments with external parties" width="800">
</picture>

**Figure 93 · Payments with external parties** · [Legend](13-how-to-read-the-figures.md)

The dashed frame holds the tracked Wallets, and only internal Nodes have them. The cloud provider and the hotel are external Nodes. Lines run from an orange dot to a chevron: 100 euros leave a Wallet of the Booking Team for the cloud provider, and the hotel's payment for the booking app enters the frame. The hatched box is those 100 euros, a cost of the Booking Team and no revenue of the organization, recorded once through the Purchase, which names the seller. The cloud capacity is an external Offering with no Wallet.

### A manual sale

- **18.14** A manual sale is a recorded fixed-amount payment that an internal Node receives from another Node, naming no sold Offering and no Contract.
- **18.15** A manual sale lands on the default Wallet of the selling Node.
- **18.16** Revenue from a manual sale belongs to the selling Node and to none of its Offerings.
- **18.17** An external Node cannot be the seller in a manual sale.
- **18.18** A manual sale paid by an internal Node records the payer's cost reading as a Fixed Cost, Offering COGS or General COGS; no default applies.

> **Example · Manual sale**
>
> The hotel pays the Booking Team 40 euros for a one-time setup. The record names no sold Offering and no Contract: it is a manual sale. The 40 euros land on the Booking Team's default Wallet. This revenue belongs to the Booking Team and to none of its Offerings.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-7.dark.svg">
<img src="figures/fb-money-7.svg" alt="A manual sale" width="800">
</picture>

**Figure 94 · A manual sale** · [Legend](13-how-to-read-the-figures.md)

Read the middle row from the orange dot to the chevron. The hotel, an external Node, pays 40 euros for a one-time setup, and the payment lands on the default Wallet of the Booking Team. The hatched box is the manual sale. The two dashed slots above it show what its record leaves empty: a sold Offering and a Contract. The plain line named revenue reading leads to the revenue of the Booking Team, none of its Offerings. The dashed cost reading ends in a hollow circle: it is open, since only an internal payer has one.

### Direct Transfers outside the P&L

- **18.19** Direct Transfer classifies capital or another Node transfer without P&L effect, including Investment disbursements and Joint Venture payouts of retained revenue.
- **18.20** A Direct Transfer changes Wallet balances and never appears in a P&L.
- **18.21** A Direct Transfer can be marked as a loan: the Node that receives it, the borrower, then owes its amount to the Node that makes it, the lender.
- **18.22** A Direct Transfer that records an amount released by an Investment, a payout of retained revenue, the repayment of a loan or the payment of its interest is never a loan.
- **18.23** A loan can state a repayment date, the date by which the borrower repays its amount and pays any interest.
- **18.24** A loan can state its interest: a fixed amount that the borrower pays to the lender on top of the amount of the loan.
- **18.25** The repayment of the amount of a loan is recorded as one or more Direct Transfers from the borrower to the lender; each names the loan it repays.
- **18.26** The payment of the interest of a loan is recorded as one or more Direct Transfers from the borrower to the lender; each names the loan whose interest it pays.

> **Example · The disbursement as a Direct Transfer**
>
> When the Milestone "the first hotel is live" is accepted, the head office's Active Investment in the Booking Team releases its disbursement of 2,000 euros, once. It is recorded as a Direct Transfer from the head office to the Booking Team. The balance of a Wallet of the head office falls by 2,000 euros and the balance of a Wallet of the Booking Team rises by 2,000 euros. Neither P&L shows the transfer: the 2,000 euros are neither revenue of the Booking Team nor a cost of the head office.

> **Example · A loan to the Reviews Team**
>
> On 1 March 2027 the head office transfers 10,000 euros to the Reviews Team. The transfer is recorded as a Direct Transfer and marked as a loan, with a repayment date of 31 December 2027 and interest of 250 euros. The head office is the lender and the Reviews Team is the borrower. The Reviews Team repays the 10,000 euros with two Direct Transfers to the head office: 4,000 euros on 30 September 2027, after which it still owes 6,000 euros, and 6,000 euros on 15 December 2027. On 15 December it also pays the 250 euros of interest, with a third Direct Transfer. Each of the three names the loan and none of them is a loan. The four Direct Transfers change Wallet balances of the two Nodes and appear in no P&L: the 250 euros are neither a cost of the Reviews Team nor revenue of the head office.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-8.dark.svg">
<img src="figures/fb-money-8.svg" alt="A Direct Transfer outside the P&amp;L" width="800">
</picture>

**Figure 95 · A Direct Transfer outside the P&L** · [Legend](13-how-to-read-the-figures.md)

The top row is the trigger. When the Milestone "the first hotel is live" is accepted, the head office's Active Investment in the Booking Team releases its disbursement, once. The hatched box is the Direct Transfer that records it: 2,000 euros from a Wallet of the head office (minus 2,000) to a Wallet of the Booking Team (plus 2,000). No line reaches the two dashed P&Ls: the 2,000 euros are no cost of the head office and no revenue of the Booking Team. The figure leaves out which Wallet of each Node is used.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-8-2.dark.svg">
<img src="figures/fb-money-8-2.svg" alt="A loan, its repayment and its interest" width="800">
</picture>

**Figure 96 · A loan, its repayment and its interest** · [Legend](13-how-to-read-the-figures.md)

The hatched box is a Direct Transfer marked as a loan. On 1 March 2027 the head office, the lender, transfers 10,000 euros to the Reviews Team, the borrower, which then owes them. The loan states a repayment date and interest of 250 euros. The three rows below go back to the lender: repayments of 4,000 and 6,000 euros and the interest. Each is a Direct Transfer that names the loan, and none is a loan. No line reaches the dashed P&Ls: no P&L shows any of the four transfers, the interest included. The figure leaves out the Wallets used.

## Reading a P&L

What a P&L shows and how it reads the recorded values: revenue routed by Revenue Splits, the general pool divided by one of four allocation methods, the derived revenue and margins of an Offering and of a Node, and the P&L objectives, which serve only for comparison. The margins that the first block reads are defined later, in Revenue and margins of an Offering and Revenue and margins of a Node.

### What a P&L shows

- **19.1** P&L means profit and loss. It shows revenues, costs and margins for a selected period, calculated from recorded values.
- **19.2** Revenue, cost totals, gross margin, net margin and margin percentages of a P&L are derived values.
- **19.3** Organization-level readings exclude external Nodes.

> **Example · One set of values, two periods**
>
> The Booking Team records the same values in January, February and March: the hotel's payment of 800 euros, and 200 euros of Offering COGS on the booking app, from the Purchases of the data pipeline and of the cloud capacity. Read for March, its P&L shows revenue of 800 euros, a gross margin of 600 euros (75 percent) and a net margin of 600 euros (75 percent). Read for the first quarter, the same recorded values give revenue of 2,400 euros, a gross margin of 1,800 euros (75 percent) and a net margin of 1,800 euros (75 percent). Every total and margin, cost totals included, comes from a formula, and none is written by hand. A reading at the level of the organization leaves out the hotel, an external Node.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-5.dark.svg">
<img src="figures/fig-5.svg" alt="Recorded values, two readings" width="800">
</picture>

**Figure 97 · Recorded values, two readings** · [Legend](13-how-to-read-the-figures.md)

The hatched region holds the recorded values of the Booking Team: each month from January to March, the hotel's payment of 800 euros and two costs of 100 euros, both Offering COGS on the booking app, from the data pipeline and the cloud capacity. The hotel is an external Node outside organization-level readings, and its payment is revenue of the Booking Team. Two stems marked Formula read the same values for two periods. Every line of both P&Ls, cost totals included, is marked Derived. The figure leaves out Revenue Splits, General COGS, the manual sale and P&L objectives.

### Routed revenue in a P&L

- **19.4** Revenue that a Revenue Split routes away reduces the revenue of the Offering or Node on whose Wallet it arrived; that Offering or Node reads its net revenue, after the routed amounts.
- **19.5** An internal Node reads an amount routed to its default Wallet as shared revenue, separate from the sales of its own Offerings.
- **19.6** An amount routed to an Offering Wallet is shared revenue of that Offering, read apart from its sales, and counts in that Offering's margin.
- **19.7** Shared revenue that another Revenue Split routes onward reduces the shared revenue of the Offering or Node that passes it on.
- **19.8** A routed amount keeps the reference to the Offering whose sale produced it; an amount routed from a manual sale names no Offering.
- **19.9** A P&L reads the routed amounts as they were recorded; it neither performs nor recalculates a Revenue Split.

> **Example · A split read in two P&Ls**
>
> In April the hotel pays 800 euros under its Purchase, which carries the tag Partner, and the guesthouse pays 200 euros under its own Purchase, with no tag. The Standalone split selects Partner and routes 500 basis points (5%) of the hotel's 800 euros, 40 euros, from the booking app's Offering Wallet to the head office's default Wallet. The booking app reads its net revenue: 1,000 euros of sales less the 40 euros routed away, 960 euros. The head office reads the 40 euros as shared revenue, apart from any sales of its own Offerings; the head office, a Container Node, owns none. The amount keeps the reference to the booking app, whose sale produced it. Both P&Ls read the 40 euros as they were recorded; neither performs nor recalculates the split.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-12.dark.svg">
<img src="figures/fb-money-12.svg" alt="One routed amount, two P&amp;Ls" width="800">
</picture>

**Figure 98 · One routed amount, two P&Ls** · [Legend](13-how-to-read-the-figures.md)

Two P&Ls for April, read top to bottom: a minus subtracts, and an equals sign gives the result above it. The booking app sells 800 euros to the hotel, tagged Partner, and 200 to the guesthouse, with no tag. The Standalone split selects Partner and routes 500 basis points (5%) of the 800 euros. The hatched box is the routed amount, 40 euros, recorded once. Both P&Ls read it as recorded: the booking app as routed away, leaving 960, and the head office, which owns no Offering, as shared revenue. The figure leaves out a destination on an Offering Wallet.

### Dividing the general pool

- **19.10** When a P&L is read, the general pool is divided among the Node’s Offerings by the Node’s allocation method.
- **19.11** O2A defines four allocation methods: Proportional to revenue, Equal split, Proportional to headcount and Weighted.
- **19.12** A Node that states no allocation method uses Proportional to revenue.
- **19.13** The amounts allocated to the Offerings and the amount left unallocated always add up to the general pool.
- **19.14** General COGS that the allocation assigns to no Offering, for example because no Offering of the Node takes part, stays a separate line of the Node's P&L. It reduces no margin.

> **Example · The testing tool in the general pool**
>
> Take a month in which only the booking app and the integration service of the Booking Team take part in the allocation, and no Revenue Split routes away from the booking app's Offering Wallet. That month the Booking Team records 100 euros for a testing tool with no target Offering: it is General COGS of the Booking Team and goes into its general pool. The Booking Team states no allocation method, so when the P&L of that month is read the pool is divided Proportional to revenue: the booking app, with 800 euros of net revenue, takes 80 euros, and the integration service, with 200 euros from its scope "booking import", takes 20 euros. The 80 and 20 euros allocated and the 0 euros left unallocated add up to the pool of 100 euros. If in another month no Offering of the Booking Team took part in the allocation, the 100 euros for the testing tool would stay on a separate line of the Booking Team's P&L and reduce no margin.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-13.dark.svg">
<img src="figures/fb-money-13.svg" alt="Dividing the general pool" width="800">
</picture>

**Figure 99 · Dividing the general pool** · [Legend](13-how-to-read-the-figures.md)

Read from left to right. The testing tool, 100 euros of General COGS with no target Offering, goes into the hatched general pool of the Booking Team, the amount being divided. The Booking Team states no method, so the P&L of that month splits the pool by the default, Proportional to revenue: 80 euros to the booking app (800 euros of net revenue) and 20 to the integration service (200 euros). The dashed slot holds what no Offering takes, empty that month. The figure leaves out the other methods and when an Offering takes part in the allocation.

### The four allocation methods

- **19.15** Proportional to revenue divides the general pool in proportion to the net revenue of each Offering that takes part in the allocation.
- **19.16** Equal split gives the same share of the general pool to each Offering that takes part in the allocation.
- **19.17** Proportional to headcount divides the general pool in proportion to the allocation headcount stated on each Offering that takes part.
- **19.18** The allocation headcount of an Offering serves only this method. It is distinct from the employee headcount of a Node.
- **19.19** Weighted divides the general pool by a weight in basis points stated for each Active Offering of the Node; the weights total exactly 10,000 basis points.

> **Example · One pool, four methods**
>
> Take a month in which the Booking Team's only Active Offerings are the booking app and the integration service, and its general pool is 1,000 euros; both Offerings take part in the allocation. Proportional to revenue, with net revenue of 800 and 200 euros, gives them 800 and 200 euros of the pool. Equal split gives 500 euros to each. Proportional to headcount, with an allocation headcount of 3 stated on the booking app and 1 on the integration service, gives 750 and 250 euros; these numbers serve only this method and are distinct from the 5 employees of the Booking Team. Weighted, with weights of 6,000 and 4,000 basis points that total 10,000, gives 600 and 400 euros.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-14.dark.svg">
<img src="figures/fb-money-14.svg" alt="One pool, four methods" width="800">
</picture>

**Figure 100 · One pool, four methods** · [Legend](13-how-to-read-the-figures.md)

Each column is one allocation method dividing the same general pool of the Booking Team, 1,000 euros, between two Active Offerings that both take part: the booking app and the integration service. The hatched row is the base each method divides by. Below it, each Offering's row gives what it brings to that base, then its share of the pool in orange; every column adds up to 1,000 euros. The Booking Team's employee headcount, 5, sits apart, because the allocation headcount of 3 and 1 is stated on each Offering. The figure leaves out the default method.

### Revenue and margins of an Offering

- **19.20** The revenue of an Offering is the revenue of its sales, less what Revenue Splits route away from its Offering Wallet, plus the shared revenue routed to its Offering Wallet.
- **19.21** The total COGS of an Offering is its Offering COGS plus the General COGS allocated to it.
- **19.22** The gross margin of an Offering is its revenue minus its total COGS.
- **19.23** The net margin of an Offering is its gross margin minus the Fixed Costs attributed to it.

> **Example · The booking app's month**
>
> In a month in which no Revenue Split claims the booking app's Offering Wallet, the hotel pays 800 euros under its Purchase of the booking app, and the Revenue Split of the Hotel suite routes 700 euros to that Wallet as shared revenue: with nothing routed away, the booking app's revenue is 1,500 euros. That month the Booking Team's general pool is 100 euros, and only the booking app and the integration service take part in the allocation. Divided Proportional to revenue, the pool gives the booking app 80 euros, since its 1,500 euros are 80 percent of the 1,875 euros of net revenue of the two, and 20 euros to the integration service, with 375 euros. The booking app's total COGS is 280 euros: 200 euros of Offering COGS on the booking app, from the Purchases of the data pipeline and of the cloud capacity, and the 80 euros of General COGS. Its gross margin is 1,220 euros. A support tool of 100 euros, a Fixed Cost of the Booking Team attributed to the booking app, leaves a net margin of 1,120 euros.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-15.dark.svg">
<img src="figures/fb-money-15.svg" alt="The booking app&#x27;s month" width="800">
</picture>

**Figure 101 · The booking app's month** · [Legend](13-how-to-read-the-figures.md)

The receipt is the booking app's Offering P&L for one month, read top to bottom: a minus subtracts, a plus adds, and an equals sign gives the result above it. Two lines with a point bring in the revenue, read apart: 800 euros of sales from the hotel's Purchase and 700 euros of shared revenue from the Hotel suite's Revenue Split. The hatch marks the revenue, 1,500 euros. The bracket groups the two COGS lines into 280 euros. The figure leaves out the Wallet, the allocation of the 80 euros of General COGS and the margin percentages.

### Revenue and margins of a Node

- **19.24** The revenue of a Node is the revenue of its Offerings, plus its revenue that belongs to no Offering, plus the shared revenue routed to its default Wallet.
- **19.25** The revenue of Root also includes the part of each Bundle's revenue that the Bundle's Revenue Split leaves unallocated.
- **19.26** The gross margin of a Node is its revenue minus the Offering COGS of its Offerings and the General COGS allocated to them.
- **19.27** The net margin of a Node is its gross margin minus its Fixed Costs, including those attributed to its Offerings.
- **19.28** A margin is read as an amount and as a percentage of the corresponding revenue. With zero revenue the percentage is undefined.

> **Example · The Booking Team's month**
>
> In April the booking app reads 960 euros of revenue, and the manual sale of 40 euros that the hotel pays adds revenue that belongs to the Booking Team and to none of its Offerings. Nothing is routed to the Booking Team's default Wallet, so the Booking Team's revenue is 1,000 euros. Its gross margin is 800 euros, 80 percent: the revenue less 200 euros of Offering COGS on the booking app, from the Purchases of the data pipeline and of the cloud capacity. Its net margin is also 800 euros, 80 percent. In a month with no revenue, both percentages would be undefined.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-pnl.dark.svg">
<img src="figures/fig-pnl.svg" alt="The P&amp;L of a Node" width="800">
</picture>

**Figure 102 · The P&L of a Node** · [Legend](13-how-to-read-the-figures.md)

The left column is the booking app's P&L, the middle is the Booking Team's P&L for April, and the right holds what reaches the Node without passing through an Offering. Lines with a point lead each part to the line where it counts. The 200 euros of Offering COGS, from the data pipeline and the cloud capacity, reach both gross margins. With no Fixed Cost in April, each net margin equals its gross margin. The hatch marks the Node's margins. The dashed slot, shared revenue, is empty. The figure leaves out General COGS and the payroll charge, which Root pays.

### P&L objectives

- **19.29** A P&L objective is a target margin that CA-PLMGMT may set for one Unit Type at one Node Lifecycle Stage.
- **19.30** Each pair of Unit Type and Node Lifecycle Stage has at most one P&L objective.
- **19.31** A P&L objective names one margin, gross or net, and is a percentage of the corresponding revenue.
- **19.32** An objective of zero means break-even, a negative objective accepts a loss and a positive objective sets a profit target.
- **19.33** An absent P&L objective is not an objective of zero.
- **19.34** A P&L objective serves comparison only: it never changes how a P&L is calculated and it is never a recorded value.

> **Example · Objectives by stage**
>
> In CA-PLMGMT the organization sets three P&L objectives for the Unit Type "App units": at the stage "Launch" a gross margin of minus 20 percent of revenue, which accepts a loss; at "Growth" a net margin of zero, which means break-even; at "Scale" a net margin of 15 percent, a profit target. An objective holds for every Node of the type at that stage. It sets no objective for the Unit Type "Platform units", and that absence is not an objective of zero. The Booking Team's current stage is "Growth": its April P&L is calculated as always, and its net margin of 80 percent can be compared with the objective of zero for "App units" at "Growth". The Messaging Team and the Reviews Team are at "Growth" too, so their P&Ls are read against the same objective. No Node of the type is at "Launch" or "Scale" yet, so those two objectives apply to no Node today. The objective changes no line of the P&L and is never a recorded value.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-configuration-8.dark.svg">
<img src="figures/fb-configuration-8.svg" alt="P&amp;L objectives by stage" width="800">
</picture>

**Figure 103 · P&L objectives by stage** · [Legend](13-how-to-read-the-figures.md)

Each row is a Unit Type, and each cell of the "App units" row is one of its Node Lifecycle Stages. A cell holds at most one P&L objective. The dashed slot of "Platform units" is an absent objective, which is not an objective of zero. On the right, the Booking Team is a Node of "App units" at Growth. A plain line labelled compared only runs from its April net margin of 80 percent to the hatched objective of Growth. The figure leaves out the stages of "Platform units".

## Equity

The Cap Table of an internal Node, the ways it changes, and how its equity changes only through an Investment and its Milestones while that Investment is Active.

### What a Cap Table records

- **20.1** A Cap Table records the equity structure of an internal Node.
- **20.2** Every internal Node has exactly one Cap Table from creation; an external Node has no Cap Table of its own. Each Cap Table identifies the Node whose equity it records.
- **20.3** Cap Table holders may be Nodes or individual persons; a Person holder is not a Node, while an outside legal entity uses an external Node.
- **20.4** A basis point is one hundredth of a percentage point; 10,000 basis points equal 100 percent.
- **20.5** A Cap Table totals exactly 10,000 basis points, while Revenue Split destinations total at most 10,000.

> **Example · Cap Table**
>
> The Booking Team's Cap Table has two holders: the head office, a Node, with 7,000 basis points (70%), and the unit lead, a Person holder, with 3,000 (30%). The total is exactly 10,000 basis points (100%).
>
> A Revenue Split need not reach that total: the Hotel suite's split gives 7,000 basis points (70%) to the booking app's Offering Wallet and 2,000 (20%) to the data pipeline's, 9,000 in all, and 1,000 basis points (10%) stay unallocated.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-9.dark.svg">
<img src="figures/fb-money-9.svg" alt="What a Cap Table records" width="800">
</picture>

**Figure 104 · What a Cap Table records** · [Legend](13-how-to-read-the-figures.md)

The plain line joins the Booking Team, an internal Node, to its one Cap Table, the frame that records its equity. Each row is a holder with its share: the head office, a Node, with 7,000 basis points (70%), and the unit lead, a Person holder, with 3,000 (30%). The hatched box is the point: the shares add up to exactly 10,000 basis points (100%). The figure leaves out how the Cap Table was set and how it changes, external Nodes, and the Hotel suite's Revenue Split, whose destinations total 9,000 basis points (90%).

### How a Cap Table changes

- **20.6** A Cap Table changes in four ways only: its first allocation at the creation of its Node, a direct edit, an Investment, and a Milestone of an Investment that moves equity.
- **20.7** A new internal Node other than Root or a contract node holds all of its own equity, unless its first allocation states otherwise.
- **20.8** That first allocation can give the equity to the Parent of the Node or to Root, or divide it among several holders.
- **20.9** At its creation, Root holds all of its own equity.
- **20.10** Every equity change retains attributable history of what changed, when, between which holders and under which Contract or Milestone.
- **20.11** Equity is independent of revenue allocation and operating hierarchy; an equity change moves no cash and contributes no P&L revenue, cost or margin.

> **Example · The first Cap Tables and a direct edit**
>
> At its creation the head office, Root, holds all 10,000 basis points of its own Cap Table. The Technology Department is created with a first allocation that gives all of its equity to Root, so the head office holds all 10,000 basis points of the Technology Department's Cap Table. Later, while no Investment is Active on the Technology Department, a direct edit moves 1,000 basis points from the head office to its lead, a Person holder: 9,000 and 1,000. Each change retains its history: what changed, when and between which holders. None of these changes moves cash or adds revenue, cost or margin to any P&L.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-10.dark.svg">
<img src="figures/fb-money-10.svg" alt="How a Cap Table changes" width="800">
</picture>

**Figure 105 · How a Cap Table changes** · [Legend](13-how-to-read-the-figures.md)

The right column lists the four ways a Cap Table can change; the two used here are solid, the Investment and its Milestone dashed. A line with a chevron joins each way to the Cap Table it sets: the first allocation gives the Technology Department's equity to the head office, and the hatched direct edit later moves 1,000 basis points to its lead. On the left, Root holds all of its own Cap Table, and the dashed box is the history each change keeps. No change moves cash or reaches a P&L. It leaves out what an Investment would change.

### Equity under an Active Investment

- **20.12** While an Investment is Active on a Node, the equity of that Node changes only through that Investment and its Milestones.
- **20.13** A Milestone that moves equity moves it from holder to holder among the existing holders, the investors and the investee of its Investment.
- **20.14** A Cap Table can be edited directly only while no Investment is Active on its Node; the Cap Table of a contract node is never edited directly.
- **20.15** At most one Investment is Active on an investee at a time.
- **20.16** A new Investment on an investee cannot be signed while another Investment is Active on it.

> **Example · Equity while the Investment is Active**
>
> The head office's Investment in the Booking Team is Active, and the Booking Team's Cap Table holds 7,000 basis points for the head office and 3,000 for the unit lead. When the Investment's Milestone M2, "the booking app reaches 200 seats", is accepted, the Milestone moves 1,000 basis points from the head office, the investor, to the unit lead, an existing holder: 6,000 and 4,000. While the Investment is Active, the Cap Table cannot be edited directly, and the Booking Team's equity changes only through this Investment and its Milestones. An Investment of the Technology Department in the Booking Team cannot be signed while the head office's Investment is Active on it.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-money-11.dark.svg">
<img src="figures/fb-money-11.svg" alt="Equity under an Active Investment" width="800">
</picture>

**Figure 106 · Equity under an Active Investment** · [Legend](13-how-to-read-the-figures.md)

The ink rail is time for the Booking Team. Before the head office's Investment is Active and after it ends, the Cap Table can be edited directly. In the hatched Active span, equity changes only through that Investment and its Milestones: once M2 is accepted, 1,000 basis points (10%) move from the head office to the unit lead, so 7,000 and 3,000 become 6,000 and 4,000. The dashed band marked "While Active" holds what the span closes: a direct edit, and the signing of an Investment of the Technology Department in the Booking Team. The figure leaves out disbursements.
