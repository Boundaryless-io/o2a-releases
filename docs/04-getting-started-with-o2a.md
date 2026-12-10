# Getting Started with O2A

**The story of the example company.** ACME Digital Leisure Services is a fictional company, and every example on this site uses it. It sells digital services to hotels and guesthouses, such as a booking app and review tools. It grew the way many companies grow: one team built the booking app, other teams formed around it, and the head office paid for everything. Nobody can say which team makes money. The data pipeline of the Technology Department is a cost that no team chose, and when two teams want to start a product together, nothing says who puts in what and who gets what back.

With O2A, ACME writes down what it already is, in terms that every team, the finance department and its software read the same way. Each team is a Node with its Offerings: the Booking Team provides the booking app, and the Technology Department provides the data pipeline. The Booking Team buys runs of the pipeline through a Purchase, at a price published on a Billable Interface, so the cost of the pipeline lands where it is used. Each internal Node reads its own P&L. When the Booking Team and the Technology Department start the Insights Venture, a Joint Venture creates it as a new Node, with a Cap Table that records who holds what. [The example company](12-the-example-company.md) has the whole case, with its figures and the table that every example refers to.

This page is a way in. The pages of O2A are listed below in the order we suggest reading them in.

Start with [What is O2A](03-what-is-o2a.md): what the standard is for, what it covers and what it leaves to each organization. Then read [Language, configuration, implementation](05-language-configuration-implementation.md), which separates the language of O2A from the choices of one organization and from the running organization.

The Fundamentals follow the order in which an organization is set up and works:

- [Configuration](06-configuration.md): the Configuration Artifacts an organization writes before it operates. Key sections: [Seven kinds of Configuration Artifact](06-configuration.md#seven-kinds-of-configuration-artifact), [The required configuration basis](06-configuration.md#the-required-configuration-basis).
- [Nodes](07-nodes.md): Root, the tree of internal Nodes, external Nodes, Unit Types and Node archetypes. Key sections: [What a Node is](07-nodes.md#what-a-node-is), [Root and the tree of Nodes](07-nodes.md#root-and-the-tree-of-nodes), [What a Unit Type is](07-nodes.md#what-a-unit-type-is), [What a Node archetype is](07-nodes.md#what-a-node-archetype-is).
- [Offerings & Composition](08-offerings-and-composition.md): what Nodes provide, how prices are formed on Billable Interfaces, and how Offerings relate and combine into Bundles. Key sections:
  - [Offerings](08-offerings-and-composition.md#offerings): what an Offering is, who owns it and how it is classified.
  - [Billable Interfaces](08-offerings-and-composition.md#billable-interfaces): where the price lives, its versions and the fourteen business equations in six families.
  - [Shared services, the life of an Offering and external Offerings](08-offerings-and-composition.md#shared-services-the-life-of-an-offering-and-external-offerings): shared-service Offerings, how they are charged and who pays, the life of an Offering, and external Offerings and their terms.
  - [Composition](08-offerings-and-composition.md#composition): the base dynamic, Relations, Bundles, composed cost and Need coverage.
- [Contracts](09-contracts.md): Purchase, Revenue Split and Investment, their states and their Milestones. Key sections: [What a Contract is](09-contracts.md#what-a-contract-is), [What a Purchase is](09-contracts.md#what-a-purchase-is), [What a Revenue Split is](09-contracts.md#what-a-revenue-split-is), [What an Investment is](09-contracts.md#what-an-investment-is).
- [Payments, equity and results](10-payments-equity-and-results.md): Wallets and payments, costs, Cap Tables, and how a P&L is read. Key sections: [Wallets and the unit of account](10-payments-equity-and-results.md#wallets-and-the-unit-of-account), [What a P&L shows](10-payments-equity-and-results.md#what-a-pl-shows), [Revenue and margins of a Node](10-payments-equity-and-results.md#revenue-and-margins-of-a-node), [What a Cap Table records](10-payments-equity-and-results.md#what-a-cap-table-records).

Four reading aids help along the way. [Actions](11-actions.md) lists, for each thing that can be done, the statements that govern it, and [The example company](12-the-example-company.md) presents the case that all the examples use. [How to read the figures](13-how-to-read-the-figures.md) explains the marks of the figures, and the [Glossary](14-glossary.md) gives each term with the statements it rests on.

## How to read the standard

O2A is given as an *information architecture*, a set of pages that each open with their own introduction. The pages that state the standard, from What is O2A to the Fundamentals, continue in *blocks*, grouped into sections on the longer pages. A block holds **ratified statements**, and the statements are the standard itself. Every statement is numbered, and the reading aids and other documents cite it by its number.

Each block comes with an example from [the same invented company](12-the-example-company.md) and with a figure, so that every statement can be read in one way only. When an example or a figure seems to differ from a statement, **the statement prevails**. A link next to every figure leads to the page that explains the marks the figures use.

Four reading aids follow the Fundamentals and add no rule of their own.

- [Actions](11-actions.md) is grouped by the main entities of the model, from Configuration Artifact and Node to Contract, Wallet, P&L and Cap Table, and gives for each act on them, such as creating a Node or signing an Investment, the statements that govern it.
- [The example company](12-the-example-company.md) presents the organization that every example uses, with its numbers.
- [How to read the figures](13-how-to-read-the-figures.md) shows each mark the figures use and how to read it.
- The [Glossary](14-glossary.md) defines each term from the statements it rests on and cites them, so that every term keeps one meaning.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-reading-standard.dark.svg">
<img src="figures/fig-reading-standard.svg" alt="How to read the standard" width="800">
</picture>

**Figure 5 · How to read the standard** · [Legend](13-how-to-read-the-figures.md)

The objects of the O2A documentation, from the outside in. Each page from What is O2A to the Fundamentals opens with an introduction and continues in blocks, grouped into sections on the longer pages. Inside a block, the hatched box holds the ratified statements: they are the standard itself. The example and the figure below them interpret the statements and use the same company and the same marks throughout; when they seem to differ, the statement prevails. On the right, the four reading aids that follow the Fundamentals help read the statements and add no rule of their own.
