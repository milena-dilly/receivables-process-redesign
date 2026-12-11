# Traceability matrix

| Objective | Business rule | Requirement | User story | Test |
|---|---|---|---|---|
| OBJ-1 | BR-01 | FR-01, FR-02 | US-01 | `test_no_limit_means_no_credit` · UAT-01 |
| OBJ-1 | BR-02 | FR-02 | US-01 | `test_term_above_30_days_rejected` · UAT-04 |
| OBJ-2 | BR-03 | FR-02 | US-01 | `test_within_limit_approved`, `test_exceeding_available_limit_rejected` · UAT-02, UAT-03 |
| OBJ-2 | BR-08 | FR-02 | US-02 | `test_overdue_invoice_blocks_credit`, `test_other_customers_invoices_ignored` · UAT-05, UAT-06 |
| OBJ-4 | BR-04 | FR-03 | US-03 | `test_d1_reminder`, `test_due_today_is_not_overdue` · UAT-07 |
| OBJ-4 | BR-05 | FR-03 | US-03 | `test_d10_call` · UAT-07 |
| OBJ-4 | BR-06 | FR-03 | US-03 | `test_d20_formal_notice` · UAT-07 |
| OBJ-4 | BR-07 | FR-03 | US-03 | `test_d30_extrajudicial_notice` · UAT-07 |
| OBJ-4 | BR-04..07 | FR-04 | US-03 | `test_paid_invoice_stops_collection` · UAT-08 |
| OBJ-4 | — | FR-03 | US-04 | `test_worklist_sorted_most_overdue_first_and_excludes_paid` · UAT-09 |
| OBJ-1..4 | — | FR-05 | US-05 | Dashboard (`docs/index.html`) · UAT-10 |
| — | BR-09 | FR-01 | — | Manual: limit review with owner approval · UAT-11 |
