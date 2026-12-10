# What is O2A

O2A (Open Organization Alliance) is the **open standard for company world models**, maintained by Boundaryless and open to co-developers. A *company world model* is a structural map of an organization that people and software agents can both read. O2A is written for modular, composable organizations made of autonomous units. It can describe any organization, from a functional one to a network of small units, because it names only the objects every organization has:

- units (**Nodes**, from a team to a subsidiary)
- what they provide (**Offerings**)
- the agreements between them (**Contracts**)
- the payments, equity and results that follow.

O2A writes down what several schools of organization design have converged on. Team Topologies, Domain-Driven Design, Simon Wardley's evolution frameworks, Haier's Rendanheyi, Org Topologies and BetaCodex come from different problems and arrive at three kinds of unit, as we argued in [Everybody Is Saying the Same Thing in Organizational Development](https://through-the-boundary.simonecicero.com/p/ttb-4-everybody-is-saying-the-same) (*Through the Boundary*, June 2026). O2A names them with three of its Node archetypes: Core, Supporting and Generic. It adds the grammar of contracts the six schools lack, with three types of Contract: buying (Purchase), sharing revenue (Revenue Split) and investing (Investment).

The six schools, in one line each:

- [Team Topologies](https://teamtopologies.com) (Matthew Skelton and Manuel Pais) organizes software teams into four types with three ways of interacting.
- [Domain-Driven Design](https://www.domainlanguage.com/ddd/) (Eric Evans) shapes software and teams around business domains, split into core, supporting and generic subdomains.
- [Wardley Mapping](https://learnwardleymapping.com) (Simon Wardley) maps a value chain by how evolved each component is, from genesis to commodity.
- [Rendanheyi](https://www.rendanheyi.com) (Haier) runs a company as thousands of micro-enterprises with their own P&L, bound by contracts with users and with each other.
- [Org Topologies](https://www.orgtopologies.com) (Alexey Krivitsky and Roland Flemm) maps team archetypes by the scope of work they own.
- [BetaCodex](https://betacodex.org) (Niels Pflaeging) structures an organization from the periphery that faces the market, with a center that serves it.

The standard is a **thin waist** on purpose, like the narrow middle of an hourglass. It covers as few concepts as possible, so that many organizational models fit below it, and many organizational implementations and uses fit above it. Two uses come first. Software for a neighboring domain, such as governance or goal setting, can extend to organizational structure in the terms of O2A. Two organizations can share contracts and relationships in the same words, each on its own systems.

The aim is a substrate on which an organization describes itself as a system of semi-autonomous Nodes, bound by the agreements organizations use most: partnerships, purchases and investments. Each unit has its own P&L, which can be compared with a target margin for units of its type at their stage. O2A defines a minimal language for converging on the same meanings. It prescribes no software architecture, API, storage engine or user interface.

This page shows what this release of O2A covers and leaves open, with an example from the fictional company of the site and the six schools side by side. Getting Started and Language, configuration, implementation come next.

**Who maintains O2A.** Boundaryless maintains O2A and releases it under the MIT License. Each statement of the Fundamentals is ratified: a maintainer at Boundaryless has read it and approved its exact words, and a statement changes only in a new release. The name Open Organization Alliance stands for the organizations that use the standard and help to develop it: adopters, software teams and practitioners who propose changes and test them in their own work. To propose a change, open an issue in the [O2A repository](https://github.com/Boundaryless-io/o2a-releases/issues).

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-hourglass.dark.svg">
<img src="figures/fig-hourglass.svg" alt="O2A as a thin waist" width="800">
</picture>

**Figure 1 · O2A as a thin waist**

## Nodes, Offerings and Contracts

The convergence that O2A writes down describes an organization made of *modules*: semi-autonomous units that can be added, moved or recombined as the organization changes. Three objects follow from that picture.

The modules are [Nodes](07-nodes.md), and the parties outside the organization, such as a customer or a supplier, are Nodes too. What a Node provides to other Nodes is an [Offering](08-offerings-and-composition.md). Offerings can combine into Bundles, and in this way small parts add up to larger services. Modules that work together need terms that every party can read, so O2A writes their agreements as [Contracts](09-contracts.md). [Payments, equity and results](10-payments-equity-and-results.md) then follows the money between Nodes, and the Cap Table and the P&L of each internal Node.

In [the example company](12-the-example-company.md), ACME Digital Leisure Services, the Booking Team is a Node and its booking app is an Offering. The hotel buys the app through a Purchase, and the Booking Team buys the data pipeline of the Technology Department through another. The figure shows the three objects and how they connect.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-three-objects-2.dark.svg">
<img src="figures/fig-three-objects-2.svg" alt="Nodes, Offerings and the three types of Contract" width="800">
</picture>

**Figure 2 · Nodes, Offerings and the three types of Contract** · [Legend](13-how-to-read-the-figures.md)

The three objects of O2A are Nodes, Offerings and Contracts, and a Contract is a Purchase, a Revenue Split or an Investment. The figure draws one of each in ACME. The hotel buys the booking app, which the Booking Team provides, and pays 800 euros a month. A Revenue Split sends 5% of the revenue on the app's Wallet to the head office, 40 of those 800 euros. In an Investment, the head office puts 2,000 euros into the Booking Team and holds 70% of its equity. Arrows are money or capital and start at the orange dot.

### What O2A covers and leaves open

- **1.1** O2A means Open Organization Alliance.
- **1.2** O2A is a semantic standard for organizational structure, offerings, agreements and value flows.
- **1.3** O2A does not prescribe a software architecture, API, storage engine or user interface.

> **Example · Two organizations, one set of terms**
>
> [The company](12-the-example-company.md) used in every example on this site is fictional. It sells digital services. It buys cloud capacity from a cloud provider through a Purchase, at 2 euros per hour. For 50 hours, it pays 100 euros.
>
> Suppose that each organization describes itself in its own O2A model. In each model, the other party is an external Node, a party outside the organization. For the company, the cloud capacity is an external Offering. The company records its terms as the cloud provider offers them. A Wallet is a balance container for payments. The cloud capacity has no Wallet, and the 100 euros are a cost of the company. For the cloud provider, the cloud capacity is one of its own Offerings, with its own Offering Wallet.
>
> The two organizations run different software, each with its own architecture, API, storage engine and user interface. O2A prescribes none of them. The terms of the deal mean the same whatever software records them: a Purchase, 2 euros per hour, 50 hours, 100 euros.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-thin-waist.dark.svg">
<img src="figures/fig-thin-waist.svg" alt="What O2A covers and leaves open" width="800">
</picture>

**Figure 3 · What O2A covers and leaves open** · [Legend](13-how-to-read-the-figures.md)

Above are two organizations from [the case used in every example on this site](12-the-example-company.md): the company that sells digital services, and the cloud provider that sells it cloud capacity. A line runs from each into the waist, which is hatched: O2A, one semantic standard for structure, offerings, agreements and value flows. Below, each organization's own software is a dashed open slot: its software architecture, API, storage engine and user interface, none of them prescribed by O2A.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/tab-convergence.dark.svg">
<img src="figures/tab-convergence.svg" alt="Six schools, three kinds of unit" width="800">
</picture>

**Figure 4 · Six schools, three kinds of unit** · [Legend](13-how-to-read-the-figures.md)

Each row is a school with its own term for each kind of unit. In the Rendanheyi row, "Node" is Haier's own word for the supporting Micro-Enterprise; in O2A all three would be Nodes. Thin rules group the schools by level, units above and teams below; BetaCodex sits with the teams because its cells are team-sized, but its economics belong to units. The hatched row is O2A: its Node archetypes Core, Supporting and Generic write down what the six schools converge on. The figure leaves out the enabling team of Team Topologies and the archetypes Container and Unspecified.
