# User acceptance test plan

**Participants:** owners (sign-off), counter & sales team, finance.
**Environment:** sample customers and invoices in `prototype/sample_*.csv`, reference date 2026-03-15.
**Exit criteria:** all tests passed, or failures with an agreed workaround signed off by the owners.

| ID | Story | Steps | Expected result | Who |
|---|---|---|---|---|
| UAT-01 | US-01 | Try a credit sale for Consumer F (no limit) | Refused, immediate payment offered | Sales |
| UAT-02 | US-01 | Credit sale within limit for Electrician A | Approved | Sales |
| UAT-03 | US-01 | Credit sale above available limit | Refused, available amount shown | Sales |
| UAT-04 | US-01 | Credit sale with a 45-day term | Refused | Sales |
| UAT-05 | US-02 | Credit sale for Builder B (overdue invoice) | Refused, "credit blocked until paid" | Sales |
| UAT-06 | US-02 | Credit sale for a customer with no overdue invoices | Not affected by other customers' debts | Sales |
| UAT-07 | US-03 | Generate the worklist for 2026-03-15 | Each overdue invoice shows the step for its days overdue | Finance |
| UAT-08 | US-03 | Mark an overdue invoice as paid and regenerate | Invoice leaves the worklist | Finance |
| UAT-09 | US-04 | Review worklist order | Most overdue first | Finance |
| UAT-10 | US-05 | Review the monthly dashboard | Unsecured share, overdue, bad debt and revenue by phase | Owners |
| UAT-11 | — | Change a limit | Change recorded only with owner approval | Owners |

## Sign-off

| Role | Name | Date | Result |
|---|---|---|---|
| Owner | | | |
| Finance | | | |
| Sales lead | | | |
