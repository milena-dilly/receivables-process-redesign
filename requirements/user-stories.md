# User stories and acceptance criteria

## US-01 · Check credit at the counter
**As a** salesperson **I want** to see whether a customer can buy on credit **so that** the decision follows the policy and not personal relationships.

```gherkin
Scenario: Customer without an approved limit
  Given a customer with no approved credit limit
  When I try to register a credit sale
  Then the sale is refused with the reason "No approved credit limit"
  And immediate payment options are offered

Scenario: Sale within the available limit
  Given a customer with a R$5,000 limit and R$2,000 in open invoices
  When I register a R$1,000 credit sale with a 30-day term
  Then the sale is approved

Scenario: Sale above the available limit
  Given a customer with a R$5,000 limit and R$2,000 in open invoices
  When I register a R$3,500 credit sale
  Then the sale is refused and the available amount (R$3,000) is shown

Scenario: Term above 30 days
  When I register a credit sale with a 45-day term
  Then the sale is refused
```

## US-02 · Block credit for late payers
**As an** owner **I want** customers with overdue invoices to be blocked from new credit **so that** exposure does not grow.

```gherkin
Scenario: Customer with an overdue invoice
  Given a customer with an invoice one day overdue
  When a new credit sale is attempted
  Then it is refused with "credit blocked until paid"

Scenario: Another customer's debt does not block
  Given customer A has an overdue invoice
  When customer B, who has no overdue invoices, buys within the limit
  Then the sale is approved
```

## US-03 · Follow the collection cadence
**As** finance **I want** each overdue invoice to show the next step **so that** nobody has to remember who to chase.

```gherkin
Scenario Outline: Next step by days overdue
  Given an open invoice <days> days past the due date
  Then the next step is "<step>"
  Examples:
    | days | step                 |
    | -5   | Not due              |
    | 0    | Not due              |
    | 1    | Automatic reminder   |
    | 10   | Phone call           |
    | 20   | Formal notice        |
    | 30   | Extrajudicial notice |

Scenario: Paid invoice
  Given an invoice paid after the due date
  Then no collection step is shown
```

## US-04 · Daily worklist
**As** finance **I want** a list each morning sorted by days overdue **so that** the most urgent cases come first.

```gherkin
Scenario: Worklist order and content
  Given two overdue invoices and one paid invoice
  When the worklist is generated
  Then only the overdue invoices appear
  And the most overdue one is first
```

## US-05 · Monthly results
**As an** owner **I want** a monthly view of unsecured share, overdue balance, bad debt and revenue **so that** I can see whether the change is working.

```gherkin
Scenario: Monthly report
  Given a closed month
  When the report is generated
  Then it shows unsecured share, overdue balance, bad debt and revenue by phase
```
