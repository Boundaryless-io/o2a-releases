# Lens: read existing documents through O2A

The person gives you documents they already have: an org chart, a list of teams, a service catalog, a price list, a budget, an agreement between units, a deck about a reorganization. You read them through O2A. You describe; you do not redesign. A proposal is the job of Configure (`configure.md`), which can start from your report.

## Steps

1. **Take the inventory.** List every element the documents name, in the person's own words:
   - units: teams, departments, business units, subsidiaries, ventures;
   - people and roles;
   - what is provided: products, services, internal services, platforms;
   - prices, fees, rates, recharges;
   - customers, segments, suppliers, partners, investors;
   - agreements: sales, recharges between units, revenue sharing, joint initiatives, funding, loans;
   - money: budgets, cost centers, accounts, targets, margins;
   - ownership and equity.
2. **Read each element in O2A.** Use the table below as a starting point, then read the statements it points to before you write the reading. When an element fits two O2A constructs, give both and say what would decide between them.
3. **Mark each reading.** Clear, ambiguous, or outside O2A. Outside O2A means that no statement covers it: HR policies, software, legal form, individual performance. Say so plainly.
4. **Name the gaps.** List what O2A needs to know that the documents do not say. Typical gaps: which units may contain other units, who pays for internal services, how each Offering is priced (its business equation), which customer segment each external buyer belongs to.
5. **Write the report** with `templates/lens-report.md`.

## Common readings

These are reading aids, not rules. Each points to the statements that decide.

| In the documents | Often read in O2A as | Read |
|---|---|---|
| the company, the group, the holding at the top | Root, the one Node at the top of the operating hierarchy | 4.6 to 4.12 |
| a team, department, business unit, subsidiary, venture | an internal Node | 4.1, 4.2 |
| a kind of unit with common rules ("product teams", "regional offices") | a Unit Type, a category of Nodes defined by the organization | 5.1 to 5.10 |
| the role of a kind of unit (revenue-generating, enabling, commodity, holding) | a Node archetype: Core, Supporting, Generic, Container or Unspecified; Container only for units that own no Offering, such as a holding that sells nothing itself | 5.11 to 5.26 |
| a person, a manager, an employee, an individual investor | never a Node; a person can hold equity in a Cap Table | 4.5; 20.3 |
| a customer company, supplier, partner, investing company or fund | an external Node | 4.13 to 4.16; section 6; 20.3 |
| a customer segment | a Customer type in CA-CUSNED | 3.29; 6.4, 6.5 |
| a customer problem or job | a Need in CA-CUSNED | 3.30, 3.31 |
| a product or service sold | an ordinary Offering | 8.1 to 8.12 |
| a catalog category | an Offering Taxonomy Type | 8.11 to 8.16 |
| a price list, a pricing model | a Billable Interface version and its business equation | section 9 |
| an internal service for many units (HR, legal, IT support), charged as a share of revenue, per employee or as a fixed amount | a shared-service Offering and its payment model | 10.1, 10.9 to 10.12 |
| an internal service charged per use (per run, per call, per hour) | an ordinary Offering that the other units buy through Purchases | 10.9; 17.17; section 13 |
| a package of products | a Bundle, which belongs to the organization; or an ordinary Offering, when one Node buys the parts and prices the package itself (the base dynamic) | 11.1, 11.2; 11.25 onward; 11.34 |
| an internal sale between units, a purchase from a supplier | a Purchase | section 13 |
| revenue sharing between units | a Revenue Split | section 14 |
| a joint initiative that creates a new unit | a Joint Venture and its contract node | section 15 |
| funding a unit in exchange for equity | an Investment | section 16 |
| an account, a cost center, a pot of money | a Wallet, or a cost of a Node | section 17 |
| a growth stage of a unit ("pilot", "scale-up") | a Node Lifecycle Stage in CA-UNILIF | 3.3, 3.21 to 3.26 |
| a margin target by kind of unit and stage | a P&L objective in CA-PLMGMT | 19.29 to 19.34 |
| rules on which units may sell outside | CA-GTMACC | 3.8, 3.38 |

When none fits, look the word up in `references/glossary.json`, including the other names of each term, then search the text of `references/statements.json`.

## Rules for this mode

- Read, do not decide. "This could be a Unit Type of its own or part of 'product teams'" is a lens finding; choosing is Configure.
- Keep the person's words next to the O2A term, so they can check your reading.
- A document can say something that breaks a statement, for example a person listed as a unit, or a unit with two parents. Report it with the statement, and leave the fix to the person.
- Name people by role, not by name, unless the person asks otherwise.
