# Language, configuration, implementation

O2A is based on three key concepts.

- The **language** is O2A itself: a small set of concepts, with the rules that connect them, for looking at an organization as a system of Nodes, Offerings and Contracts.
- The **configuration** is what one organization decides about itself in that language, such as its Unit Types, its classifications of Offerings and its Customer types and Needs, each area held in a Configuration Artifact. Configuration tailors the language to one organization and sets the bounds within which its Nodes, Offerings and Contracts take shape. O2A holds the rules of configuration, and each organization holds its own values.
- The **implementation** is that configuration in use: one organization described by its actual Nodes, Offerings and Contracts and their values. Here the word never means software.

No Node, Offering or Contract can be created before the configuration that governs it exists. A figure shows how each level depends on the one to its left, and [the example company](12-the-example-company.md) shows the values it chose.

The page closes with the three kinds of value: **authored**, **recorded** and **derived**. The configuration is made of authored values; the implementation also holds recorded and derived values. The Fundamentals follow, starting from Configuration.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-levels-2.dark.svg">
<img src="figures/fig-levels-2.svg" alt="One language, two configurations, two implementations" width="800">
</picture>

**Figure 6 · One language, two configurations, two implementations** · [Legend](13-how-to-read-the-figures.md)

The dashed frame is the language: Unit Type and Offering Taxonomy Type, the same concepts for both organizations. Arrows start at orange dots and point to what depends on them. Each hatched box is one organization's configuration. Org A has Squads and Platforms and classifies its Offerings as Apps and Platform APIs. Org B has Business units, Teams and Shared services, with Client projects and Internal services. Below, Org A has eight small Nodes in one level under Root. In Org B the Shared services sit directly under Root, and each Business unit contains its Teams.

### What configuration is

- **2.1** Configuration is the process by which an organization tailors O2A to its structure.
- **2.2** A Configuration Artifact holds an organization's configuration for a defined area, under the configuration governance rules.
- **2.3** O2A contains the configuration rules, not an organization's actual configuration values.

> **Example · Chosen values**
>
> The organization's Unit Types are "Corporate units", "App units", "Platform units" and "Shared service units". Its Customer type is "Hotels". Its Needs are "Take bookings online" and "Plan staff shifts". Its Offering Taxonomy Types include "Applications" and "Platform services". These are the organization's own choices: none comes from O2A.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fb-configuration-1.dark.svg">
<img src="figures/fb-configuration-1.svg" alt="What configuration is" width="800">
</picture>

**Figure 7 · What configuration is** · [Legend](13-how-to-read-the-figures.md)

Read each row from left to right. On the left are three of the seven kinds of Configuration Artifact that O2A defines: O2A holds their rules and none of the values. Each arrow starts at an orange dot: the organization tailors O2A to its structure. The hatched region holds the organization's own values, its Unit Types, Customer type, Needs and Offering Taxonomy Types, and none of them comes from O2A. The figure leaves out the other four kinds, the hierarchy permissions of CA-UNITYP, the governance states of each artifact and the order in which the artifacts depend on each other.

### Authored, recorded and derived values

- **2.4** Every value is authored, recorded or derived.
- **2.5** Someone decides an authored value.
- **2.6** A recorded value describes something that happened.
- **2.7** A formula computes a derived value from source data.

> **Example · One value per kind**
>
> Version 1 of the booking app's Billable Interface says 10 euros per seat: someone decided that rate, so it is an authored value. The hotel's payment of 800 euros is a recorded value, because it describes something that happened. The booking app's gross margin in the P&L of the month is a derived value: a formula computes it as the booking app's revenue minus its total COGS ([see Payments](10-payments-equity-and-results.md#revenue-and-margins-of-an-offering)), from the recorded payments and costs.

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fig-6.dark.svg">
<img src="figures/fig-6.svg" alt="Three kinds of value" width="800">
</picture>

**Figure 8 · Three kinds of value** · [Legend](13-how-to-read-the-figures.md)

Each row is one of the three kinds of value. The authored row holds the rate of version 1 of the booking app's Billable Interface, 10 euros per seat. The recorded row holds the hotel's payment of 800 euros and the booking app's costs, a dashed open slot because the example gives no amount. Two lines marked Source data run from the recorded values into the hatched region, which carries the point: the booking app's gross margin in the P&L of the month is derived, computed as revenue minus total COGS. The figure prints no margin amount and leaves out how revenue and total COGS are made up (Revenue Splits, allocated General COGS).

<picture>
<source media="(prefers-color-scheme: dark)" srcset="figures/fp-levels.dark.svg">
<img src="figures/fp-levels.svg" alt="Language, configuration, implementation" width="800">
</picture>

**Figure 9 · Language, configuration, implementation** · [Legend](13-how-to-read-the-figures.md)

Each row reads left to right, with arrows that start at orange dots: an O2A concept, the value configured for it, and what exists under that value, such as the Booking Team and the booking app. The dashed frame is the language: concepts, no values. The hatched frame is the configuration, the company's own choices: its four Unit Types, its Offering Taxonomy Types and the required basis of four artifacts. An organization can be operational only when each artifact of that basis is Validated or Iterated; here all four are. The figure leaves out CA-UNILIF, CA-SHRSVC, CA-GTMACC and software.
