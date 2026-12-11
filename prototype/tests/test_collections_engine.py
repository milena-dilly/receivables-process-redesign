"""Tests written from the acceptance criteria in requirements/user-stories.md."""
from datetime import date
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from collections_engine import Customer, Invoice, credit_decision, next_action, daily_worklist  # noqa: E402

TODAY = date(2026, 3, 15)
def inv(iid="N1", cid="C1", amount=1000.0, due=date(2026, 3, 10), paid=None):
    return Invoice(iid, cid, amount, date(2026, 2, 8), due, paid)

# US-03 · escalation cadence (BR-04..BR-07)
def test_not_due_before_due_date():
    assert next_action(inv(due=date(2026, 3, 20)), TODAY) == "Not due"
def test_due_today_is_not_overdue():
    assert next_action(inv(due=TODAY), TODAY) == "Not due"
def test_d1_reminder():
    assert next_action(inv(due=date(2026, 3, 14)), TODAY) == "Automatic reminder"
def test_d10_call():
    assert next_action(inv(due=date(2026, 3, 5)), TODAY) == "Phone call"
def test_d20_formal_notice():
    assert next_action(inv(due=date(2026, 2, 23)), TODAY) == "Formal notice"
def test_d30_extrajudicial_notice():
    assert next_action(inv(due=date(2026, 2, 13)), TODAY) == "Extrajudicial notice"
def test_paid_invoice_stops_collection():
    assert next_action(inv(due=date(2026, 2, 1), paid=date(2026, 3, 1)), TODAY) == "Paid"

# US-01 / US-02 · credit decision (BR-01, BR-02, BR-03, BR-08)
def test_no_limit_means_no_credit():
    ok, why = credit_decision(Customer("C1", "x", 0), 100, 30, [], TODAY)
    assert not ok and "No approved credit" in why
def test_term_above_30_days_rejected():
    ok, _ = credit_decision(Customer("C1", "x", 5000), 100, 45, [], TODAY)
    assert not ok
def test_within_limit_approved():
    ok, why = credit_decision(Customer("C1", "x", 5000), 1000, 30, [inv(amount=2000, due=date(2026, 4, 1))], TODAY)
    assert ok and why == "Approved"
def test_exceeding_available_limit_rejected():
    ok, why = credit_decision(Customer("C1", "x", 5000), 3500, 30, [inv(amount=2000, due=date(2026, 4, 1))], TODAY)
    assert not ok and "available: 3000.00" in why
def test_overdue_invoice_blocks_credit():
    ok, why = credit_decision(Customer("C1", "x", 50000), 10, 30, [inv(due=date(2026, 3, 14))], TODAY)
    assert not ok and "blocked" in why
def test_other_customers_invoices_ignored():
    ok, _ = credit_decision(Customer("C2", "y", 5000), 1000, 30, [inv(cid="C1", due=date(2026, 3, 1))], TODAY)
    assert ok

# US-04 · daily worklist
def test_worklist_sorted_most_overdue_first_and_excludes_paid():
    customers = {"C1": Customer("C1", "A", 1000)}
    rows = daily_worklist([inv("a", due=date(2026, 3, 14)), inv("b", due=date(2026, 2, 1)),
                           inv("c", due=date(2026, 2, 1), paid=date(2026, 3, 1))], customers, TODAY)
    assert [r["invoice"] for r in rows] == ["b", "a"]
