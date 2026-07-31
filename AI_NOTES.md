# AI Notes

## How this was built

The initial spec and implementation plan were drafted with Claude Code. I then manually reviewed the design, adjusted several decisions to better fit the assignment, and verified the final behavior through testing and direct API checks.

Claude Code was used to generate the initial boilerplate and implementation scaffolding. I then refined the code and review points to make sure the final result matched the assignment requirements and behaved consistently.

## Design decisions I reviewed and changed

I made a few important decisions before and during implementation:

- **Storage is in-memory for now.**  
  I chose in-memory storage instead of a JSON file because it keeps the project simpler, avoids file I/O, and makes testing more deterministic for a take-home assignment.

- **Date format uses `DD-MM-YYYY`.**  
  I reviewed the original date handling and kept the date format consistent with the implementation choice used in the project. This required custom validation rather than relying only on a default parser.

- **Expense IDs are UUIDs, not auto-incrementing integers.**  
  I preferred UUIDs because they are more realistic for an API and avoid depending on sequential IDs.

- **Amount must always be greater than 0.**  
  Zero and negative amounts are rejected as invalid input.

- **Category is free-text, not a fixed enum.**  
  I kept category as a free-text string so valid user-entered categories are not rejected just because they are not in a predefined list.

- **Category matching is normalized.**  
  I updated the code so category values are handled in a consistent way during storage and lookup. This avoids mismatches when a category is entered with different capitalization, such as `Healthcare` and `healthcare`.

- **Expenses are returned in a consistent sorted order.**  
  I adjusted the response logic so the newest expenses appear first when listing records.

## What I validated

I checked the implementation by running the test suite and by manually calling the API endpoints.

Validation included:

- creating an expense
- listing expenses
- filtering by category
- calculating totals
- deleting expenses
- confirming invalid input is rejected
- checking that category matching works even when capitalization differs

I also verified the Swagger/OpenAPI docs load correctly.

## What I changed after reviewing the AI output

I reviewed the AI-generated spec, plan, and code before accepting them. The main changes I made were:

- choosing in-memory storage for simplicity
- using UUIDs for expense IDs
- keeping category as free-text instead of a fixed list
- enforcing positive-only amounts
- normalizing category handling so searches do not fail because of capitalization differences
- keeping the list output ordered so the newest expenses appear first

## Notes on AI use

AI was used to speed up the first draft of the project structure, implementation plan, and boilerplate code. I then reviewed and adjusted the code manually to make sure the final behavior was clean, consistent, and aligned with the assignment.