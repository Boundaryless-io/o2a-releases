# Contracts

A **Contract** is a formal agreement between at least two distinct Nodes; a party may be an external Node. O2A recognizes exactly three types of Contract: Purchase, Revenue Split and Investment.

The page has five parts.

- **Every Contract** comes first: parties, Contract terms kept apart from Interface terms, the states a Contract can take, the path each type follows, and Milestones and their acceptance.
- **Purchases** come next: one Node buys exactly one Offering from another, may agree its own values for Interface terms and, under Fixed price per scope, records each accepted scope as a Reached Milestone.
- **Revenue Splits** follow: they route inbound revenue from source collection points through Fixed Percentage shares, in three variants, with tags, claims and integral splits.
- **Joint Ventures**, the variant that creates a *contract node*, have a part of their own.
- **Investments** close the page: an Investment sets the Cap Table allocation of an existing internal Node and may schedule disbursements, and the last block shows the effects that some Milestones carry.

The examples continue [the case of the earlier pages](12-the-example-company.md): the hotel, the Booking Team, the Technology Department and the head office, joined here by a design studio, a venture fund and the Insights Venture. The next page, Payments, equity and results, follows the payments these Contracts produce.

## Every Contract

### What a Contract is

- **12.1** A Contract is a formal agreement between at least two party Nodes.
- **12.2** O2A recognizes exactly these Contract types: Purchase, Revenue Split and Investment.
- **12.3** Contract terms contain the agreement itself and remain distinct from Interface terms.
- **12.4** A Contract party may be an external Node.
- **12.5** Contract parties identify at least two distinct Nodes; two roles held by one Node do not satisfy that requirement.

> **Example · Three Contracts, one of each type**
>
> Three Contracts of the case show the three types O2A recognizes, each between two distinct Nodes. In a Purchase, the hotel, an external Node, buys the booking app from the Booking Team; in a Revenue Split between the Booking Team and the Technology Department, its partner in building the booking app, a share of 500 basis points (5%) of the revenue that reaches the booking app's Offering Wallet goes to the Technology Department; an Investment of the head office sets the equity allocation of the Booking Team and schedules 2,000 euros of capital from the head office to it. The Contract terms of the Purchase hold the agreement between the hotel and the Booking Team, and they stay distinct from the Interface terms, such as the 10 euros per seat that version 1 of the booking app's Billable Interface publishes. A Purchase with the Booking Team as both buyer and seller would not be a Contract: its two roles would be held by one Node.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-contract-types.dark.svg">
<img src="figures/fig-contract-types.svg" alt="Three types of Contract" width="800">
</picture>

**Figure 65 · Three types of Contract** · [Legend](13-how-to-read-the-figures.md)

Each column is one type of Contract, with its two party Nodes and the line that says what the Contract does between them. The plain line is the Offering bought. In the split, 500 basis points (5%) of the revenue that reaches the booking app's Offering Wallet go to the Technology Department. The Investment sets the equity of the Booking Team; its line carries only the capital. The hatched box is the hotel, an external Node. The figure leaves out the split's residual, the Cap Table, the Milestone, the Joint Venture variant and the states of a Contract.

### The states of a Contract

- **12.6** O2A governs the lifecycle state of a Contract.
- **12.7** Draft means the terms are being prepared and the Contract has no effect.
- **12.8** Signed means that all the parties have agreed and the Contract is not yet Active.
- **12.9** Active permits the concrete Contract’s applicable effects; Terminated records completion or cancellation.
- **12.10** An incomplete Draft does not establish that signing or activation is permitted.

> **Example · A Revenue Split through its four states**
>
> A Revenue Split between the Booking Team and the head office gives the head office a share of the booking app's revenue. It starts as Draft. While its terms are being prepared it has no effect, and a Draft that still lacks its share does not establish that signing or activation is permitted. When the Booking Team and the head office have both agreed, it is Signed: it still routes nothing, because it is not yet Active. Once Active, it routes 40 euros of the hotel's 800-euro payment to the head office. When its one-year term ends, it becomes Terminated, which records its completion.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-18.dark.svg">
<img src="figures/fb-agreements-18.svg" alt="The states of a Contract" width="800">
</picture>

**Figure 66 · The states of a Contract** · [Legend](13-how-to-read-the-figures.md)

The top row shows one Revenue Split between the Booking Team and the head office in its four states. In Draft its terms are being prepared and it has no effect; in Signed all the parties have agreed and it routes nothing. The hatched box is Active, the only state that permits its effects: the dashed frame shows it routing 40 euros of the hotel's 800-euro payment to the head office. Terminated follows the end of its one-year term. The figure leaves out what an incomplete Draft permits, the cancellation of a Signed split and the other types of Contract.

### The path of a Contract

- **12.11** A Purchase follows Draft → Active → Terminated.
- **12.12** A Purchase is never Signed: its agreement and its activation are one moment.
- **12.13** A Revenue Split follows Draft → Signed → Active → Terminated.
- **12.14** An Investment follows Draft → Signed → Active → Terminated.
- **12.15** Apart from the contract node of a Joint Venture and the Cap Table allocation of an Investment, the effects of a Revenue Split or an Investment start at activation: routing, disbursements and Milestone effects.
- **12.16** A Contract cannot skip a state, except for the cancellation of a Signed Revenue Split or Investment.
- **12.17** A Signed Revenue Split or Investment can be cancelled before it becomes Active: it goes from Signed to Terminated.
- **12.18** A cancellation before activation records when and why it happened, and that the Contract never became Active.

> **Example · A Purchase never Signed, an Investment cancelled**
>
> The hotel's Purchase of the booking app starts as Draft and becomes Active at the moment the hotel and the Booking Team agree: it is never Signed, and it later becomes Terminated. Suppose instead that the head office's Investment in the Booking Team is cancelled after it is Signed: it goes from Signed straight to Terminated. The cancellation records its date, 10 March, its reason, a change in the head office's plans, and that the Investment never became Active. No disbursement was released, so the 2,000 euros never left the head office. The Cap Table that the Investment set at signature, 7,000 basis points to the head office and 3,000 to the unit lead, stays.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-m3.dark.svg">
<img src="figures/fb-m3.svg" alt="The path of a Contract" width="800">
</picture>

**Figure 67 · The path of a Contract** · [Legend](13-how-to-read-the-figures.md)

The dashed columns are the four states, and each lane follows one Contract. The hotel's Purchase goes from Draft straight to Active, then Terminated: never Signed. The Revenue Split goes through Draft, Signed and Active, and routes from Active; its step to Terminated is drawn open, since it ends with its one-year term. In the supposed lane, the head office's Investment is cancelled on 10 March after it is Signed: the hatched shortcut leads from Signed to Terminated, so no disbursement is released. The reason for the cancellation, the Milestones and the Cap Table stay out.

### Milestones and their acceptance

- **12.19** A Contract can have Milestones.
- **12.20** A Milestone describes the condition that guarantees its acceptance.
- **12.21** Every Milestone belongs to exactly one Contract and has an identifier unique within that Contract.
- **12.22** Milestone states are Pending and Reached; the only transition is Pending → Reached.
- **12.23** Pending means the Milestone has not been accepted; Reached means it has been accepted.
- **12.24** Accepting a Milestone records the time of acceptance and does not change the state of its Contract.

> **Example · The Milestone the first hotel is live**
>
> One Milestone of the head office's Investment in the Booking Team is "the first hotel is live", with the identifier M1, unique within that Investment; it belongs to that Contract alone. M1 describes the condition that guarantees its acceptance: the hotel's Purchase of the booking app is Active. M1 stays Pending until it is accepted. When it is accepted, it becomes Reached and the time of acceptance, 2 April at 10:00, is recorded; it never goes back to Pending, and the Investment stays Active.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-m2.dark.svg">
<img src="figures/fb-m2.svg" alt="Milestone M1, from Pending to Reached" width="800">
</picture>

**Figure 68 · Milestone M1, from Pending to Reached** · [Legend](13-how-to-read-the-figures.md)

Milestone M1, "the first hotel is live", describes its condition: the hotel's Purchase of the booking app is Active. M1 belongs to one Contract, the head office's Investment in the Booking Team. A single arrow joins Pending (not accepted) to Reached (accepted), and none leads back. The dashed line marks the acceptance on the time rail, 2 April at 10:00, and the Investment reads Active on both sides of it. The hatch marks Reached. Who accepts the Milestone, when the condition comes to hold and the Milestone's effects stay out of the figure.

## Purchases

### What a Purchase is

- **13.1** A Purchase is a Contract through which one Node buys exactly one Offering from another Node.
- **13.2** A buyer is the Node that buys an Offering through a Purchase.
- **13.3** A seller is the Node that sells through a Purchase or a manual sale.
- **13.4** The Purchase seller must own the sold Offering, except when Root sells a Bundle.
- **13.5** A Purchase never has two external Nodes as parties.

> **Example · One unit buys from another**
>
> The Technology Department is a Node of Unit Type "Platform units". It owns an Offering, the data pipeline. The data pipeline's Billable Interface says: Unit based, 5 euros per run. The Offering Unit is the run. The Booking Team buys the data pipeline through a Purchase: the Booking Team is the buyer and the Technology Department the seller. For 20 runs in a billing period, the amount is 100 euros.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-2.dark.svg">
<img src="figures/fb-agreements-2.svg" alt="What a Purchase is" width="800">
</picture>

**Figure 69 · What a Purchase is** · [Legend](13-how-to-read-the-figures.md)

The top row is a Purchase: the Booking Team buys one Offering, the data pipeline, from the Technology Department, its owner. 20 runs at 5 euros come to 100 euros, in the hatched box. On the left is the one exception to ownership: the head office, as Root, sells the Hotel suite, a Bundle of the organization. On the right, the dashed line with a cross between the hotel and the cloud provider is the Purchase O2A never allows, between two external Nodes. The Billable Interface, the Wallets and the Purchases external Nodes may make with internal Nodes stay out.

### Activating and ending a Purchase

- **13.6** A Purchase requires an Offering that is Active when the Purchase becomes Active.
- **13.7** A Purchase may agree its own values for Interface terms and SLA levels at activation.
- **13.8** Purchase termination records its exclusive coverage end and retains final covered obligations; it does not erase or zero debt.

> **Example · Agreed term**
>
> The hotel's Purchase holds its own value for one Interface term: a rate of 8 euros per seat, where version 1 publishes 10. The booking app is Active when the hotel's Purchase becomes Active, and the rate of 8 euros per seat is agreed at that moment. With 100 seats at the end of a billing period, the Purchase gives 800 euros.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-22a.dark.svg">
<img src="figures/fb-agreements-22a.svg" alt="Activating and ending a Purchase" width="800">
</picture>

**Figure 70 · Activating and ending a Purchase** · [Legend](13-how-to-read-the-figures.md)

The large frame is the hotel's Purchase of the booking app, over the ink rail of time. It runs from activation, the orange dot, to its coverage end, the hollow socket under the dashed line. The booking app is Active when the Purchase becomes Active. The hatched box is the value agreed at activation, 8 euros per seat, set level with the 10 euros that version 1 of the Billable Interface publishes. With 100 seats this gives 800 euros, which stay owed after the coverage end. The SLA levels, the payments and the states before Active stay out.

### Scopes as Purchase Milestones

- **13.9** A Purchase that uses Fixed price per scope has at least one Milestone when it becomes Active; each of its Milestones names one scope of its Interface terms.
- **13.10** For Fixed price per scope, an accepted scope is a Reached Milestone of the Purchase; that Milestone names the scope.
- **13.11** The acceptance of a scope moves no money by itself; it adds to the accepted scopes that the billing period counts.
- **13.12** A Purchase that uses another business equation has no Milestones.

> **Example · Two scopes of the integration service**
>
> The hotel also buys the integration service from the Booking Team, whose Billable Interface uses Fixed price per scope with two scopes in its Interface terms: "channel manager connection" at 300 euros and "booking import" at 200 euros. When the Purchase becomes Active it has two Milestones, each naming one of these scopes, both Pending. When "channel manager connection" becomes Reached, that scope is accepted: the acceptance moves no money by itself, and the billing period counts one accepted scope, for 300 euros. The hotel's Purchase of the booking app uses Per seat, so it has no Milestones.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-22b.dark.svg">
<img src="figures/fb-agreements-22b.svg" alt="Scopes as Purchase Milestones" width="800">
</picture>

**Figure 71 · Scopes as Purchase Milestones** · [Legend](13-how-to-read-the-figures.md)

The left column is the hotel, an external Node, with its two Purchases: the integration service, Active and on Fixed price per scope, and the booking app on Per seat. The integration service has one Milestone for each scope, 300 and 200 euros. The hatched box is the Reached Milestone, the accepted scope "channel manager connection": the billing period counts it, for 300 euros, and its acceptance moves no money. "Booking import" is still Pending. The dashed slot shows that the Per seat Purchase has no Milestones. The seller, the Booking Team, and any payment stay out.

## Revenue Splits

### What a Revenue Split is

- **14.1** A collection point is a Wallet used as a revenue entry point.
- **14.2** A Revenue Split routes inbound revenue from its source collection points to its destinations. Each destination is either an external Node or a collection point of an internal Node.
- **14.3** Collection points are a Node default Wallet or an Offering Wallet.
- **14.4** A Revenue Split allocates revenue through Fixed Percentage shares.
- **14.5** An allocation conserves the source amount.
- **14.6** An unallocated residual remains at the source collection point.
- **14.7** A Revenue Split share routed to an external Node is a payment to an external Node.

> **Example · A split on the booking app**
>
> A Revenue Split takes the booking app's Offering Wallet as its source collection point. Of the 800 euros the hotel pays there for a month, a Fixed Percentage share of 500 basis points routes 40 euros to the default Wallet of the Technology Department, a collection point of an internal Node. A share of 1,000 basis points routes 80 euros to a design studio, an external Node, and that share is a payment to an external Node. The residual of 680 euros remains at the source collection point. The 40, the 80 and the 680 euros add up to the 800 euros that arrived.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-split.dark.svg">
<img src="figures/fig-split.svg" alt="A Revenue Split" width="800">
</picture>

**Figure 72 · A Revenue Split** · [Legend](13-how-to-read-the-figures.md)

The 800 euros that arrive at the booking app's Offering Wallet, the source collection point, leave through two Fixed Percentage shares: 40 euros to the default Wallet of the Technology Department and 80 euros as a payment to the design studio, an external Node with no tracked Wallet. The hatched region is the residual of 680 euros, which stays at the source; the bottom row adds the three amounts back to 800. The split has no selection rule, so its shares apply to all the revenue that arrives. When the split is valid and when routing starts stay out.

### The three Revenue Split variants

- **14.8** A Revenue Split has one of three variants: Standalone, Bundle Linked or Joint Venture.
- **14.9** Standalone Revenue Split is created manually, may use default or Offering Wallet sources, may route to default or Offering Wallets or to external Nodes, and may be indefinite or time-bounded.
- **14.10** Bundle Linked Revenue Split is created with its Bundle; its source is the organization-owned Bundle Wallet and its destinations are component Offering Wallets.
- **14.11** The validity of a Bundle Linked Revenue Split follows its Bundle lifecycle and has no independent temporal validity.
- **14.12** Only the Joint Venture variant of Revenue Split creates a Node at Contract signature; this Node is called a contract node.

> **Example · One split of each variant**
>
> Take one Revenue Split of each of the three variants. The Standalone Revenue Split on the booking app's Offering Wallet was created manually and runs for one year. The Bundle Linked Revenue Split was created with the Hotel suite: its source is the Bundle Wallet, which the organization owns, its destinations are the Offering Wallets of the booking app and the data pipeline, and its validity follows the lifecycle of the Hotel suite. The Joint Venture between the Booking Team and the Technology Department creates a new Node at signature, the Insights Venture, its contract node. Of the three, only the Joint Venture creates a Node.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-6.dark.svg">
<img src="figures/fb-agreements-6.svg" alt="The three Revenue Split variants" width="800">
</picture>

**Figure 73 · The three Revenue Split variants** · [Legend](13-how-to-read-the-figures.md)

One column for each Revenue Split variant: the heading says how it comes about and the rail shows its time. Money runs from the source to the destinations. The Standalone source is the booking app's Offering Wallet, its destinations are left open (dashed), and it runs for one year. The Bundle Linked source is the Hotel suite's Bundle Wallet, with the Hotel suite's lifecycle. In the Joint Venture column the Booking Team and the Technology Department create the Insights Venture, the hatched contract node, at signature. The figure leaves out shares, amounts and the residual.

### Tags and where they come from

- **14.13** A tag is a label; a payment, an Offering or a Contract can carry zero or more tags.
- **14.14** An Offering can carry tags, and a Contract can carry tags.
- **14.15** A payment for an Offering carries the tags of the Offering and, when it is made under a Contract, the tags of that Contract.
- **14.16** A shared-service charge carries the tags of its Offering.
- **14.17** A manual sale carries its own tags.

> **Example · Three payments and their tags**
>
> The hotel's payment of 800 euros for the booking app is made under its Purchase, so it carries the tags of the booking app, which has none, and the tag of the Purchase, Partner. The payroll service carries the tag Payroll, so its charge of 50 euros for one month of the Booking Team carries Payroll. The Booking Team also records a manual sale of 40 euros from the hotel for a setup: it names no Offering and no Contract, and it carries its own tag, Setup.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-7.dark.svg">
<img src="figures/fb-agreements-7.svg" alt="Tags and where they come from" width="800">
</picture>

**Figure 74 · Tags and where they come from** · [Legend](13-how-to-read-the-figures.md)

Each row shows where the tags of a payment come from; the tags sit on the lines. The hatched box is the hotel's payment of 800 euros, which takes the tags of the booking app (none) and of the hotel's Purchase (Partner), so it carries Partner. The Booking Team's one-month charge of 50 euros carries Payroll, the tag of the payroll service. The manual sale of 40 euros from the hotel names no Offering and no Contract (dashed) and carries its own tag, Setup. The figure leaves out how a Revenue Split reads tags.

### Selecting revenue for a split

- **14.18** A Revenue Split can select incoming revenue at its source collection point according to the presence of a tag or any other agreed rule systems.
- **14.19** Without a selection rule, the Revenue Split applies to all incoming revenue at its source collection point.
- **14.20** A Revenue Split never routes a Direct Transfer.
- **14.21** A tag filter selects a payment when at least one payment tag exactly matches a tag listed in the filter.
- **14.22** An untagged payment does not pass a tag filter; several matching tags still produce only one allocation.
- **14.23** A payment that the selection rule excludes remains whole at the source collection point.
- **14.24** For example, a Revenue Split that selects the tag Partner allocates a payment tagged Partner; an untagged payment stays whole at the source collection point.
- **14.25** An excluded payment has not been allocated; an unallocated residual is the amount left after allocating a selected payment.

> **Example · A split that selects Partner**
>
> A Standalone Revenue Split on the booking app's Offering Wallet selects the tag Partner and has one share of 500 basis points to the head office's default Wallet. The booking app carries no tag; the hotel's Purchase carries Partner and the guesthouse's Purchase carries none. In one month the hotel pays 800 euros and the guesthouse 200: the hotel's payment is selected, 40 euros go to the head office and a residual of 760 euros stays at the source. The guesthouse's payment carries no tag, so it does not pass the filter, has not been allocated and stays whole at the source. Without the filter, the share would apply to all 1,000 euros.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-4.dark.svg">
<img src="figures/fig-4.svg" alt="A tag filter selects revenue" width="800">
</picture>

**Figure 75 · A tag filter selects revenue** · [Legend](13-how-to-read-the-figures.md)

Two payments reach the booking app's Offering Wallet, the source. Each carries the tags of its Purchase: Partner for the hotel, none for the guesthouse; the booking app carries none. The Standalone Revenue Split selects Partner, so 40 euros (500 basis points) of the hotel's 800 euros go to the head office's default Wallet and 760 euros remain. The guesthouse's 200 euros, hatched, are excluded and stay whole at the source. Without the filter the share would apply to all 1,000 euros. The figure leaves out the split's state and validity and payments with several matching tags.

### Claims and downstream splits

- **14.26** Only one Revenue Split can claim a source collection point at a time.
- **14.27** A second Revenue Split cannot claim an excluded payment or an unallocated residual at that source collection point.
- **14.28** Revenue that reaches a destination collection point can enter its own Revenue Split; the resulting route must contain no cycle.
- **14.29** A destination may replace incoming payment tags with one specified tag; otherwise it preserves them. A downstream Revenue Split examines the received tags.

> **Example · Two splits in a row**
>
> The hotel pays 1,000 euros for the Hotel suite under a Purchase that carries the tag Partner. The Bundle Linked Revenue Split, the only one that claims the Bundle Wallet, routes 700 euros to the booking app's Offering Wallet and 200 to the data pipeline's, and no second Revenue Split can claim the 100 euros left there. The booking app's Offering Wallet preserves the tags it receives, so the 700 euros enter its own Revenue Split, which selects Partner and routes 500 basis points, 35 euros, to the head office's default Wallet, leaving 665 euros. Had that destination replaced the incoming tags with the one tag Suite, the downstream split would find no Partner and the 700 euros would stay whole. The route runs from the Bundle Wallet to the booking app's Offering Wallet and on to the head office's default Wallet, with no cycle.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-9.dark.svg">
<img src="figures/fb-agreements-9.svg" alt="Claims and downstream splits" width="800">
</picture>

**Figure 76 · Claims and downstream splits** · [Legend](13-how-to-read-the-figures.md)

The hotel's 1,000 euros, tagged Partner, reach the Hotel suite's Bundle Wallet, which the Bundle Linked Revenue Split alone claims. It sends 700 euros to the booking app's Offering Wallet and 200 euros to the data pipeline's. The hatched box is the 100 euros left at the source, which no second split can claim. The booking app's Wallet keeps the tag Partner, so its own split routes 35 euros (500 basis points) of the 700 to the head office and leaves 665. The dashed box is the alternative: tags replaced by Suite, nothing selected. The figure leaves out the P&L.

### Integral splits over a whole Node

- **14.30** A Revenue Split covers one source collection point or, as an integral split, a whole Node.
- **14.31** An integral split covers every collection point of its source Node, present and future, under one allocation.
- **14.32** An integral split can be created only when no other Revenue Split claims a collection point of its source Node. While it exists, it claims all of them.
- **14.33** In an integral split, an unallocated residual remains at the collection point where the revenue arrived.
- **14.34** Only a Standalone or a Joint Venture Revenue Split can be integral.

> **Example · An integral split over the Booking Team**
>
> No Revenue Split claims any collection point of the Booking Team, so a Standalone integral split can take the whole Booking Team as its source, with no selection rule and one share of 1,000 basis points (10%) to the head office's default Wallet. It covers the Booking Team's default Wallet and the Offering Wallet of each of its Offerings, such as the booking app, the integration service and the hosting Offering, and, when the Booking Team later creates a check-in kiosk, the kiosk's Offering Wallet too, under the same allocation. Of the hotel's 800 euros on the booking app's Offering Wallet, 80 euros go to the head office and the residual of 720 euros stays there; of the 40-euro manual sale on the default Wallet, 4 euros go to the head office and 36 euros stay on the default Wallet. While the integral split exists it claims all these Wallets, so no split that selects Partner can sit on the booking app's Offering Wallet.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-10.dark.svg">
<img src="figures/fb-agreements-10.svg" alt="An integral split over the Booking Team" width="800">
</picture>

**Figure 77 · An integral split over the Booking Team** · [Legend](13-how-to-read-the-figures.md)

On the left is the Booking Team with its default Wallet, the booking app's Offering Wallet, a dashed box for its other Offering Wallets, such as the integration service's and the hosting Offering's, and the check-in kiosk's, created later. The hatched box is the integral split: Standalone, no selection rule, 1,000 basis points (10%), the whole Booking Team as source. It sends 80 of the 800 euros on the booking app's Wallet and 4 of the 40-euro manual sale to the head office; 720 and 36 euros stay. A split that selects Partner cannot sit beside it.

## Joint Ventures

### What a contract node is

- **15.1** A contract node is an internal Node like any other, with its own identity, default Wallet and Cap Table.
- **15.2** An external Node cannot be a contract node.
- **15.3** No existing Node or Contract is later turned into a contract node.
- **15.4** Being a contract node is permanent.
- **15.5** Being a contract node is independent of the Node archetype and is not a Node Lifecycle Stage.
- **15.6** When a Joint Venture terminates, its contract node terminates in the same act.
- **15.7** A contract node terminates only together with its Joint Venture, in the same act.

> **Example · The Insights Venture**
>
> The Insights Venture is the contract node of the Joint Venture between the Booking Team and the Technology Department. It is an internal Node like any other, with its own identity, default Wallet and Cap Table; the hotel, an external Node, could never be a contract node. It came into being with the Joint Venture, and no existing Node or Contract, such as the Technology Department or the hotel's Purchase, was turned into it. It stays a contract node for good, whatever Node archetype its Unit Type selects and whatever Node Lifecycle Stage it is in. It terminates only when the Joint Venture terminates, in the same act.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-m1.dark.svg">
<img src="figures/fb-m1.svg" alt="A contract node in the tree" width="800">
</picture>

**Figure 78 · A contract node in the tree** · [Legend](13-how-to-read-the-figures.md)

The blue lines are the tree of Nodes. Below the head office, the Root, are three internal Nodes: the Booking Team, the Technology Department and the Insights Venture; other children are left out. The hatched box is the Insights Venture, an internal Node with its own default Wallet and Cap Table, which the dashed Joint Venture frame creates. The hotel, an external Node, sits outside the tree and can never be a contract node. The ink rail is its life, from signature to the termination of the Joint Venture, in the same act. The figure names no Unit Type.

### Creating the contract node

- **15.8** In one act, a Joint Venture creates its contract node, the default Wallet and the first Cap Table of that Node, and sets its revenue allocation.
- **15.9** A Joint Venture names the Unit Type of its contract node.
- **15.10** A Joint Venture may name the Parent of its contract node; without one, the contract node is a direct child of Root.
- **15.11** At creation a contract node has only its default Wallet, which is the source collection point of its Joint Venture. A Joint Venture that is an integral split also covers the Offering Wallets that its contract node gains later.
- **15.12** After its creation, a contract node can own Offerings when its Unit Type permits it.

> **Example · Signing the Insights Joint Venture**
>
> When the Booking Team and the Technology Department sign their Joint Venture, one act creates the Insights Venture, its default Wallet and its first Cap Table, and sets the revenue allocation. The Joint Venture names for the Insights Venture the Unit Type "App units", which the Booking Team, the Messaging Team and the Reviews Team also have, and names no Parent, so the Insights Venture is a direct child of Root, the head office. At creation the Insights Venture has only its default Wallet, which is the source collection point of the Joint Venture. Later the Insights Venture owns an Offering, occupancy insights, because its Unit Type permits it. This Joint Venture is not an integral split, so the Offering Wallet of occupancy insights is not one of its sources.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-jv.dark.svg">
<img src="figures/fig-jv.svg" alt="What a Joint Venture creates" width="800">
</picture>

**Figure 79 · What a Joint Venture creates** · [Legend](13-how-to-read-the-figures.md)

The line on the left joins Root to its child: the Joint Venture names no Parent, so the Insights Venture sits directly under the head office. The hatched box is the contract node the Joint Venture creates at signature, with a first Cap Table, a default Wallet and the Unit Type "App units". The dashed box inside it is the Offering Wallet of occupancy insights, owned later and with no line, because this Joint Venture is not an integral split. On the right, the dashed frame is the Joint Venture with its two allocations; their shares come next.

### Constructors and their two allocations

- **15.13** Every constructor of a Joint Venture is one of its parties.
- **15.14** A Joint Venture carries two allocations among its constructors: a Cap Table allocation for its contract node and a revenue allocation.
- **15.15** The Joint Venture Cap Table allocation is independent from its revenue allocation.
- **15.16** The first Cap Table of a contract node is the Cap Table allocation of its Joint Venture. Every holder of that first Cap Table is a constructor.
- **15.17** A contract node never starts by owning itself.
- **15.18** After its creation, the equity of a contract node changes only through an Investment in that Node and the Milestones of that Investment.

> **Example · Two allocations, two sets of shares**
>
> The Booking Team and the Technology Department are the constructors of the Joint Venture, and both are its parties. The first Cap Table of the Insights Venture is the Joint Venture's Cap Table allocation: 6,000 basis points to the Booking Team, 4,000 to the Technology Department and none to the Insights Venture itself. The revenue allocation gives each constructor 5,000 basis points: the Insights Venture records a manual sale of 1,000 euros from the hotel for a market study, which lands on its default Wallet, and each constructor's share is 500 euros. The two allocations hold different shares because each is set on its own. The revenue allocation could even give each constructor zero basis points: the Joint Venture would then route nothing, all the revenue would stay with the Insights Venture, and the two constructors would share only its equity. From then on, the equity of the Insights Venture changes only through an Investment in it and the Milestones of that Investment.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-13.dark.svg">
<img src="figures/fb-agreements-13.svg" alt="Two allocations, two sets of shares" width="800">
</picture>

**Figure 80 · Two allocations, two sets of shares** · [Legend](13-how-to-read-the-figures.md)

The dashed frame is the Joint Venture. Its constructors, the Booking Team and the Technology Department, are its parties, and each row shows its two allocations. The Cap Table allocation is the first Cap Table of the Insights Venture: 6,000 and 4,000 basis points. The revenue allocation is set on its own, at 5,000 each, on the default Wallet: a manual sale of 1,000 euros from the hotel gives each constructor 500 euros. The hatched box is the point: the Insights Venture holds no share of its own first Cap Table. The plain lines leave routing open.

### Routing or retaining Joint Venture revenue

- **15.19** A Joint Venture routes revenue only to its constructors. Revenue routed to an internal constructor lands on the default Wallet of that constructor, never on an Offering Wallet of that constructor.
- **15.20** A Joint Venture states whether it routes its revenue on arrival or retains it. Without a statement it routes on arrival.
- **15.21** A Joint Venture that retains its revenue routes nothing and still claims its source: the revenue stays in the Wallets of its contract node, and the revenue allocation only records the agreed shares.
- **15.22** The revenue that a Joint Venture retains, and the costs of its contract node, are read in the P&L of that contract node, as for any other Node.
- **15.23** A payout of retained revenue to a constructor is recorded as a Direct Transfer from the contract node to that constructor. O2A defines no payout formula and guarantees neither a payout nor its time.

> **Example · Routed on arrival or retained**
>
> The Joint Venture of the Insights Venture states nothing about routing, so it routes on arrival: of the 1,000 euros of the market study on the Insights Venture's default Wallet, 500 land on the Booking Team's default Wallet and 500 on the Technology Department's, never on the booking app's Offering Wallet. A second Joint Venture between the same two Nodes, whose contract node is the Analytics Venture, states that it retains its revenue, with the same shares of 5,000 basis points each. The Analytics Venture records a manual sale of 1,000 euros from the hotel for an occupancy report. Those 1,000 euros stay in the Analytics Venture's default Wallet, the Joint Venture still claims that source, and the revenue allocation only records the agreed shares. The Analytics Venture's P&L reads those 1,000 euros as revenue that belongs to no Offering, together with its own costs, as for any other Node. Months later the Analytics Venture pays 300 euros to the Booking Team, recorded as a Direct Transfer that never appears in a P&L; O2A defines no formula for that amount and does not guarantee the payout or its time.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-14.dark.svg">
<img src="figures/fb-agreements-14.svg" alt="Routed on arrival or retained" width="800">
</picture>

**Figure 81 · Routed on arrival or retained** · [Legend](13-how-to-read-the-figures.md)

Two Joint Ventures between the Booking Team and the Technology Department, each with a contract node recording a manual sale of 1,000 euros from the hotel. The Insights Venture's Joint Venture states nothing about routing, so 500 euros goes on arrival to each constructor's default Wallet, never to an Offering Wallet. The hatched region is the Analytics Venture, whose Joint Venture retains its revenue: the 1,000 euros stays in its default Wallet and its P&L reads it with its costs. The 300 euros paid to the Booking Team months later is a Direct Transfer outside the P&L, with no formula.

### How contributions are paid

- **15.24** A contribution is paid through a Purchase or a Revenue Split, never both for the same contribution.
- **15.25** The contract node of a Joint Venture can buy contributions from other Nodes through Purchases.
- **15.26** When a Joint Venture is not an integral split, its contract node can also pay contributors through a Standalone Revenue Split on the Offering Wallet of an Offering it sells, and keep the rest.

> **Example · Paying contributors of the Insights Venture**
>
> The Insights Venture buys the data pipeline from the Technology Department through a Purchase: 20 runs at 5 euros give 100 euros in a billing period. It sells occupancy insights and pays the design studio, an external Node, for its dashboards through a Standalone Revenue Split on the Offering Wallet of occupancy insights. With a share of 1,000 basis points, 50 of the month's 500 euros of sales go to the design studio and the Insights Venture keeps the residual of 450. This is possible because the Joint Venture is not an integral split: its source stays the Insights Venture's default Wallet. The two contributions here are the data pipeline, an Offering bought through a Purchase, and the design studio's dashboards, paid through the split; each is paid in one way only.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-15.dark.svg">
<img src="figures/fb-agreements-15.svg" alt="How contributions are paid" width="800">
</picture>

**Figure 82 · How contributions are paid** · [Legend](13-how-to-read-the-figures.md)

The Insights Venture, contract node of a Joint Venture that is not an integral split, pays its two contributors in two ways. Above, it buys the data pipeline from the Technology Department through a Purchase: 20 runs at 5 euros, 100 euros. Below the rule, it pays the design studio, an external Node, for its dashboards through a Standalone Revenue Split. The hatch marks that split, on the Offering Wallet of occupancy insights: 1,000 basis points (10%) of 500 euros of sales send 50 euros to the design studio, and 450 stay. Which Wallet pays the Purchase is left open.

## Investments

### What an Investment is

- **16.1** An Investment is a Contract that sets an existing internal Node's Cap Table allocation and may schedule capital payments to that Node.
- **16.2** An Investment has one or more investor Nodes.
- **16.3** The investee must be an internal Node that exists before Contract creation.
- **16.4** An Investment references no Offering.
- **16.5** An Investment creates no Node.

> **Example · An Investment in the Booking Team**
>
> In a variant of the case, the Investment in the Booking Team has two investor Nodes: the head office and a venture fund, an external Node that needs no Customer type because it only invests. Its investee is the Booking Team, an internal Node that existed before the Investment was created. The Investment sets the equity allocation of the Booking Team and may schedule capital payments to it. It references no Offering, not even the booking app, and it creates no Node.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-investment.dark.svg">
<img src="figures/fig-investment.svg" alt="An Investment" width="800">
</picture>

**Figure 83 · An Investment** · [Legend](13-how-to-read-the-figures.md)

The dashed frame is the Investment. Its parties are two investors, the head office and the venture fund, an external Node, joined by plain lines named PARTY. The hatched box is what it sets, the equity allocation of the Booking Team, a Node that already exists, joined by a plain line named EQUITY. The line with a dot and a chevron is the flow it may schedule: capital payments. The dashed slot says it creates no new Node and references no Offering. Disbursements, the Milestone and the Cap Table are left out.

### Equity set by an Investment

- **16.6** An Investment sets an explicit resulting Cap Table allocation when it becomes Signed.
- **16.7** The allocation may redistribute existing equity.
- **16.8** The resulting Cap Table allocation of an Investment is not a Milestone effect.
- **16.9** Cancelling a Signed Investment does not reverse the Cap Table allocation it set.
- **16.10** An Investment that becomes Terminated does not roll back equity.

> **Example · The Booking Team's Cap Table after signature**
>
> In the variant with the venture fund, the head office holds all 10,000 basis points of the Booking Team's Cap Table before the Investment. When the Investment becomes Signed, it sets the resulting Cap Table: 5,000 to the head office, 2,000 to the venture fund and 3,000 to the unit lead. This allocation redistributes existing equity, and no Milestone carries it. If the parties cancel the Investment while it is Signed, before it becomes Active, the Cap Table stays at 5,000, 2,000 and 3,000. If the Investment later becomes Terminated, the equity does not roll back either.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-21.dark.svg">
<img src="figures/fb-agreements-21.svg" alt="Equity set by an Investment" width="800">
</picture>

**Figure 84 · Equity set by an Investment** · [Legend](13-how-to-read-the-figures.md)

Read along the time rail. Before the Investment, the head office holds all 10,000 basis points of the Booking Team's Cap Table. The dashed frame is the Investment, from Signed to Terminated. The hatched box is the resulting Cap Table, set when it becomes Signed: 5,000 to the head office, 2,000 to the venture fund, 3,000 to the unit lead. The crossed link says no Milestone carries it. The equity does not roll back after Active, nor when a Signed Investment is cancelled (the branch that skips Active). Disbursements and Milestone equity moves are left out.

### Disbursements and recurring streams

- **16.11** A disbursement is a capital payment that an Investment schedules from one or more of its investors to the investee: a lump sum or a bounded recurring stream.
- **16.12** A bounded recurring stream has a total amount, a number of periods and a period type: month, quarter, half-year or year.
- **16.13** With several investors, each disbursement states how its amount is divided among them, in basis points that total exactly 10,000.
- **16.14** The investee never pays a part of a disbursement.
- **16.15** An Investment may have zero disbursements.

> **Example · A lump sum and a quarterly stream**
>
> In the variant with the venture fund, the Investment in the Booking Team schedules two disbursements from its investors to the Booking Team. A lump sum of 2,000 euros is divided between the investors in basis points that total 10,000: 6,000 for the head office and 4,000 for the venture fund, that is 1,200 and 800 euros. A bounded recurring stream has a total amount of 4,000 euros, four periods and the period type quarter, with the same division: 2,400 euros from the head office and 1,600 from the venture fund. The Booking Team, the investee, pays no part of either. The Investment could also have scheduled no disbursement at all.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-16.dark.svg">
<img src="figures/fb-agreements-16.svg" alt="A lump sum and a quarterly stream" width="800">
</picture>

**Figure 85 · A lump sum and a quarterly stream** · [Legend](13-how-to-read-the-figures.md)

The dashed frame is the Investment in the Booking Team, in the variant with the venture fund. Lines with a dot carry capital from the two investors through the two disbursements to the Booking Team, the investee, which pays no part. The hatched box is the bounded recurring stream: 4,000 euros, 4 periods, period type quarter. Both disbursements use the same division, 6,000 and 4,000 basis points: 1,200 and 800 euros of the lump sum, 2,400 and 1,600 of the stream. The dashed slot shows an Investment may schedule none. Release timing is left out.

### Releasing a disbursement

- **16.16** A disbursement is released once, on a fixed date or by acceptance of a Milestone of its Investment.
- **16.17** Acceptance of a Milestone releases once each disbursement tied to it: a lump sum is paid and a stream starts. A Milestone releases only what its Investment schedules.
- **16.18** A released stream pays, in each of its periods, the total amount divided by the number of periods, and ends after its last period.
- **16.19** Each amount released is recorded as a Direct Transfer from each investor that pays it to the investee; the investor parts add up to that amount.

> **Example · Releasing the lump sum and the stream**
>
> In the variant with the venture fund, while the Investment is Active, its Milestone "the first hotel is live" is accepted and releases, once, the lump sum of 2,000 euros tied to it. That amount is recorded as two Direct Transfers to the Booking Team, 1,200 euros from the head office and 800 from the venture fund, which add up to 2,000. The venture fund is an external Node with no tracked Wallet, so its 800 euros enter the tracked Wallets and change only a Wallet of the Booking Team. The stream of 4,000 euros is released once, on a fixed date after activation, and pays 1,000 euros in each of its four quarters, 600 from the head office and 400 from the venture fund, then ends after the fourth. The Milestone releases only what the Investment schedules; the resulting Cap Table was already set when the Investment became Signed.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-24.dark.svg">
<img src="figures/fb-agreements-24.svg" alt="Releasing a disbursement" width="800">
</picture>

**Figure 86 · Releasing a disbursement** · [Legend](13-how-to-read-the-figures.md)

Each row is one investor's Direct Transfers to the Booking Team: the dot is where the money leaves, the chevron where it arrives. The hatch marks the lump sum: the accepted Milestone “the first hotel is live” releases it once, as 1,200 and 800 euros. The stream beside it has 4,000 euros over 4 quarters and pays 600 and 400 each quarter on the rail, from its fixed date until it ends after Q4. The text leaves open whether the Milestone comes before or after that date, so the lump sum has no place on the rail.

### The effects of a Milestone

- **16.20** A Milestone can carry effects, which take place when it is accepted. O2A defines three effects: Move Cash, Change Parameters and Move Equity.
- **16.21** A Milestone of an Investment can release a scheduled lump sum (Move Cash), start a scheduled bounded recurring stream (Change Parameters) or move equity (Move Equity).
- **16.22** Revenue Split Milestones may change future allocation parameters only; they never change Joint Venture equity or rewrite prior routing.
- **16.23** A Milestone of a Purchase carries no effect.
- **16.24** Milestone effects take place only while the Contract is Active.

> **Example · Four Milestones and their effects at acceptance**
>
> When M1 of the head office's Investment in the Booking Team, "the first hotel is live", is accepted on 2 April at 10:00, it releases at that moment the lump sum of 2,000 euros to the Booking Team, as a Direct Transfer (Move Cash). When M2 of the head office's Investment in the Booking Team, "the booking app reaches 200 seats", is accepted, it moves 1,000 basis points from the head office to the unit lead (Move Equity): the Cap Table of the Booking Team goes from 7,000 and 3,000 to 6,000 and 4,000. When a Milestone of the Standalone Revenue Split, "a second hotel buys the booking app under a Purchase tagged Partner", is accepted, the head office's share of future payments tagged "Partner" goes from 500 to 800 basis points: the hotel's next 800-euro payment routes 64 euros, and the 40 euros already routed stay as they were. The Milestone "channel manager connection" of the hotel's Purchase of the integration service, which the Booking Team sells at Fixed price per scope, carries no effect. The first three effects take place only while their Contracts are Active.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-agreements-17.dark.svg">
<img src="figures/fb-agreements-17.svg" alt="Four Milestones and their effects at acceptance" width="800">
</picture>

**Figure 87 · Four Milestones and their effects at acceptance** · [Legend](13-how-to-read-the-figures.md)

Columns are the three effects O2A defines; rows are the example's three Contracts. In the Investment row, M1 releases 2,000 euros on 2 April at 10:00 (Move Cash); a recurring stream is the dashed cell. The hatched cell is M2: it moves 1,000 basis points of the Booking Team from the head office to the unit lead. The Revenue Split row sits under Change Parameters: the head office's share goes from 500 to 800 basis points, the next 800-euro payment routes 64 euros, and the 40 already routed stay. The Purchase Milestone has no effect. Effects need an Active Contract.
