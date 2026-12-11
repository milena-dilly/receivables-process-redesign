"""Collections engine: a small prototype of the receivables rules.

It answers the two questions the team asks every day:
1. Can this customer buy on credit right now?   -> credit_decision()
2. What is the next collection step for this invoice? -> next_action()

Rules implemented (see requirements/BRD.md):
- BR-01  Credit sales need an approved credit limit.
- BR-02  Payment terms are at most 30 days.
- BR-03  A credit sale cannot exceed the available limit.
- BR-04..BR-07  Escalation at D+1, D+10, D+20 and D+30 after the due date.
- BR-08  Any overdue invoice blocks new credit until it is paid.

Run:  python collections_engine.py sample_invoices.csv sample_customers.csv 2026-03-15
"""
from __future__ import annotations

import csv
import sys
from dataclasses import dataclass
from datetime import date

MAX_TERM_DAYS = 30
ESCALATION = [  # (days overdue, action), checked from the most severe down
    (30, "Extrajudicial notice"),
    (20, "Formal notice"),
    (10, "Phone call"),
    (1, "Automatic reminder"),
]


@dataclass
class Customer:
    customer_id: str
    name: str
    credit_limit: float  # 0 means no approved credit


@dataclass
class Invoice:
    invoice_id: str
    customer_id: str
    amount: float
    issue_date: date
    due_date: date
    paid_date: date | None = None

    def is_open(self, today: date) -> bool:
        return self.paid_date is None or self.paid_date > today

    def days_overdue(self, today: date) -> int:
        if not self.is_open(today):
            return 0
        return max(0, (today - self.due_date).days)


def next_action(invoice: Invoice, today: date) -> str:
    """Returns the collection step due for an invoice on a given day."""
    if not invoice.is_open(today):
        return "Paid"
    days = invoice.days_overdue(today)
    for threshold, action in ESCALATION:
        if days >= threshold:
            return action
    return "Not due"


def credit_decision(customer: Customer, amount: float, term_days: int,
                    invoices: list[Invoice], today: date) -> tuple[bool, str]:
    """Decides whether a new credit sale can be approved, with the reason."""
    if customer.credit_limit <= 0:
        return False, "No approved credit limit: sell with immediate payment"
    if term_days > MAX_TERM_DAYS:
        return False, f"Term above {MAX_TERM_DAYS} days is not allowed"
    open_invoices = [i for i in invoices if i.customer_id == customer.customer_id and i.is_open(today)]
    if any(i.days_overdue(today) > 0 for i in open_invoices):
        return False, "Customer has overdue invoices: credit blocked until paid"
    exposure = sum(i.amount for i in open_invoices)
    available = customer.credit_limit - exposure
    if amount > available:
        return False, f"Exceeds available limit (available: {available:.2f})"
    return True, "Approved"


def _d(value: str) -> date | None:
    return date.fromisoformat(value) if value else None


def load_customers(path: str) -> dict[str, Customer]:
    with open(path, newline="", encoding="utf-8") as f:
        return {r["customer_id"]: Customer(r["customer_id"], r["name"], float(r["credit_limit"]))
                for r in csv.DictReader(f)}


def load_invoices(path: str) -> list[Invoice]:
    with open(path, newline="", encoding="utf-8") as f:
        return [Invoice(r["invoice_id"], r["customer_id"], float(r["amount"]), _d(r["issue_date"]),
                        _d(r["due_date"]), _d(r["paid_date"])) for r in csv.DictReader(f)]


def daily_worklist(invoices: list[Invoice], customers: dict[str, Customer], today: date) -> list[dict]:
    """The list the team works from each morning: open overdue invoices and their next step."""
    rows = []
    for inv in invoices:
        action = next_action(inv, today)
        if action in ("Paid", "Not due"):
            continue
        rows.append({"invoice": inv.invoice_id, "customer": customers[inv.customer_id].name,
                     "amount": inv.amount, "days_overdue": inv.days_overdue(today), "next_step": action})
    return sorted(rows, key=lambda r: -r["days_overdue"])


if __name__ == "__main__":
    inv_path, cust_path, day = sys.argv[1], sys.argv[2], date.fromisoformat(sys.argv[3])
    customers, invoices = load_customers(cust_path), load_invoices(inv_path)
    print(f"Collections worklist for {day.isoformat()}\n")
    for r in daily_worklist(invoices, customers, day):
        print(f"{r['invoice']:<8} {r['customer']:<26} R$ {r['amount']:>9,.2f}  {r['days_overdue']:>3}d  -> {r['next_step']}")
