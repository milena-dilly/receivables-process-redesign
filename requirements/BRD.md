# Business Requirements Document: Receivables Process Redesign

## 1. Summary
Replace informal store credit (customers buying "on tab") with a credit policy and a collections cadence, so that every credit sale has an approved limit, a due date and a defined next step, without losing the revenue base.

## 2. Problem statement
About 30% of sales were made on unsecured credit with no limit, guarantee or due date. Collection was informal. A single customer default cost R$25,000.

## 3. Objectives and success measures
| ID | Objective | Measure | Target |
|---|---|---|---|
| OBJ-1 | End unsecured credit | Share of sales on credit without an approved limit | 0% |
| OBJ-2 | Prevent large defaults | Bad debt written off per year | No default comparable to the R$25k loss |
| OBJ-3 | Protect revenue | Average monthly revenue after vs. before | Not lower |
| OBJ-4 | Make collection systematic | Overdue invoices with a defined next step | 100% |

## 4. Scope
**In scope:** credit granting, limits, payment terms, collection cadence, blocking rules, legal notice, team training.
**Out of scope:** lawsuits themselves, change of ERP, credit insurance, third-party collection agencies.

## 5. Business rules
| ID | Rule |
|---|---|
| BR-01 | A sale on credit requires an approved credit limit for the customer. Without one, the sale is paid immediately (card, Pix or cash). |
| BR-02 | Payment terms are at most 30 days from the invoice date. |
| BR-03 | Open invoices plus the new sale cannot exceed the approved limit. |
| BR-04 | On D+1 after the due date, the customer receives an automatic reminder. |
| BR-05 | On D+10, the team calls the customer. |
| BR-06 | On D+20, a formal written notice is sent. |
| BR-07 | On D+30, an extrajudicial notice is issued. Legal action is decided case by case. |
| BR-08 | Any overdue invoice blocks new credit sales for that customer until it is paid. |
| BR-09 | Limits are reviewed against payment history; changes need owner approval. |

## 6. Functional requirements
| ID | Requirement | Rules |
|---|---|---|
| FR-01 | Record an approved credit limit per customer. | BR-01, BR-09 |
| FR-02 | At the point of sale, show whether credit can be approved and why not. | BR-01, BR-02, BR-03, BR-08 |
| FR-03 | Produce a daily worklist of overdue invoices with the next collection step. | BR-04 to BR-07 |
| FR-04 | Stop collection steps as soon as an invoice is paid. | BR-04 to BR-07 |
| FR-05 | Report monthly: unsecured share, overdue balance, bad debt, revenue. | OBJ-1 to OBJ-4 |

## 7. Non-functional requirements
- Decisions must be explainable to the customer in one sentence (the reason is shown).
- The worklist must be ready before the store opens.
- Customer data is handled under Brazil's data protection law (LGPD).

## 8. Assumptions and constraints
- Small team: the solution must fit the existing ERP and spreadsheets, without new systems.
- Small-town context: relationships matter, so the rollout is gradual and communicated in advance.

## 9. Risks
| Risk | Mitigation |
|---|---|
| Losing loyal customers | Gradual rollout, limits for good payers, advance communication |
| Team bypasses the rules | Written policy, owner sponsorship, monthly review of exceptions |
| Legal notices not enforceable | Standard terms signed at credit approval; notice template reviewed by the legal reference |
