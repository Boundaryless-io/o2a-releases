# Act: do something that O2A governs

The person wants to do something that O2A governs, or to know whether they may: create a Node, publish a version of a Billable Interface, make an Offering Active, sign a Revenue Split, record a payment, read a P&L.

## Steps

1. **Find the act.** Match the request to one of the acts in `references/actions.json`, grouped by the object they concern. When no act fits, look the term up in `references/glossary.json`, or search the text of `references/statements.json`. Some statements belong to no act and to no term.
2. **Read its statements.** Each act lists the statements that govern it, word for word. Its "see also" points to related acts.
3. **Check the situation, statement by statement.** For each statement, say whether the situation meets it, breaks it, or does not say enough to tell. Ask for what is missing. If the situation is written in the format of the model, `scripts/check.py` checks part of it.
4. **Cite** every statement by its number, and the version once.
5. **Say where O2A stops,** and what the act changes once done.

## An example

"I want to make the booking app pro Active." The act is "Change the state of an Offering". Among its statements, 10.25 says that only a Draft Offering can become Active, and 10.26 that the Offering must still be valid against its Offering Taxonomy Type, the Unit Type of its owner and its business equation. By 10.27 an Offering other than a shared-service Offering needs a published Billable Interface version, and by 11.16 its required prerequisites must be Active.

The answer goes through them one by one and says what is still missing. It adds 10.28: once Active, the Offering accepts new Purchases.
