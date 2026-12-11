# As-is and to-be process maps

## As-is: informal store credit (buying "on tab")

```mermaid
flowchart LR
    A[Customer asks to buy on tab] --> B{Known customer?}
    B -- Yes --> C[Sale written on the tab<br/>no limit, no due date]
    B -- No --> D[Payment at the counter]
    C --> E[Customer pays whenever]
    E --> F{Paid?}
    F -- Yes --> G[Tab cleared]
    F -- No --> H[Someone remembers to call]
    H --> I{Paid after the call?}
    I -- Yes --> G
    I -- No --> J[Balance written off]
```

**Pain points**

- No credit check and no limit, so exposure grew without anyone noticing.
- No due date, so "late" had no meaning.
- Follow-up depended on memory and personal relationships.
- Selling continued to customers who already owed money.
- About 30% of sales went through this path. One default cost R$25,000.

## To-be: credit policy with escalation

```mermaid
flowchart LR
    A[Customer asks for credit] --> B{Approved limit?}
    B -- No --> P[Immediate payment<br/>card, Pix, cash]
    B -- Yes --> C{Overdue invoices?}
    C -- Yes --> X[Credit blocked<br/>until paid]
    C -- No --> D{Within available limit<br/>and term ≤ 30 days?}
    D -- No --> P
    D -- Yes --> E[Invoice with due date]
    E --> F{Paid by due date?}
    F -- Yes --> Z[Closed]
    F -- No --> G[D+1 automatic reminder]
    G --> H[D+10 phone call]
    H --> I[D+20 formal notice]
    I --> J[D+30 extrajudicial notice]
    J --> K[Legal action]
    G & H & I & J -. paid .-> Z
```

## What changed

| Step | As-is | To-be | Rule |
|---|---|---|---|
| Granting credit | Anyone known, no check | Credit check and approved limit | BR-01 |
| Terms | Open-ended | Up to 30 days | BR-02 |
| Exposure | Unlimited | Limited to the approved limit | BR-03 |
| Follow-up | Informal | D+1, D+10, D+20, D+30 | BR-04 to BR-07 |
| New sales to late payers | Continued | Credit blocked until paid | BR-08 |

## Rollout (~12 months, gradual)

```mermaid
gantt
    dateFormat  YYYY-MM
    axisFormat  M%m
    title Phased rollout
    section Phase 1
    New customers on the new policy       :p1, 2026-01, 4M
    section Phase 2
    Limits set for existing tabs          :p2, after p1, 4M
    section Phase 3
    Full policy for every customer        :p3, after p2, 4M
```

The Gantt uses relative months only; it shows the sequence, not real dates.
