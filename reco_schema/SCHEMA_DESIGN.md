# Reconciliation Revamp (Phase 1): MongoDB schema design

Source: `Reconciliation_Revamp_PRD.md` v0.4 (epic AUT-8133). Code: the `schema/` package (validators, indexes, `init_db`; one module per collection, see §1), `examples.py` (reference queries and an Accept write), `test_schema.py` (tested on MongoDB 7.0.14, single-node replica set: 12 of 12 pass).

> **Status: proposal.** Nothing has been applied to any shared database. The two structural choices (separate link/group records, and result generations) are recorded as decisions that need sign-off before migration work starts.

## 1. Collections at a glance

| # | Collection | Module | One document = | Main PRD tasks |
|---|---|---|---|---|
| 1 | `reconciliations` | `schema/reconciliations.py` | One reconciliation's set-up, schedule and run state | 2, 5, 6, 8, 10, 11, 12 |
| 2 | `recon_runs` | `schema/runs.py` | One run, with a copy of the set-up it ran with | 6, 10, 11, 12 |
| 3 | `recon_documents` | `schema/documents.py` | One source document (one side) in one result generation; this is the row users see | 1, 2, 6, 7, 8, 13, 14 |
| 4 | `recon_groups` | `schema/groups.py` | An invoice plus its notes on one side | 3 |
| 5 | `recon_links` | `schema/links.py` | A pair or linked set (1:1, 1:many, many:many): system pairs, forced matches, debit-note and cross-year pairs | 1, 2, 3, 13 |
| 6 | `recon_history` | `schema/history.py` | One append-only entry, either per document or for the reconciliation | 4, 5, 8 |
| 7 | `recon_group_suggestions` | `schema/suggestions.py` | One suggested group-and-link | 3 |
| 8 | `recon_reports` | `schema/reports.py` | One report job, with its retry attempts | 1, 9 |
| 9 | `recon_bulk_jobs` | `schema/bulk_jobs.py` | One bulk action, upload, delete or period release | 1, 2, 3, 5, 11, 14 |
| 10 | `recon_user_prefs` | `schema/user_prefs.py` | One user's server-side preferences per recon type | 7, 10 |
| 11 | `recon_summary_cache` | `schema/summary_cache.py` | Optional cached Summary for one recon, generation and filter set (expires after 24 h) | 10 |

Each module holds its collection name, `*_SCHEMA` validator and `*_INDEXES`. Shared pieces live in `schema/enums.py` (value sets) and `schema/fields.py` (building blocks such as `AMOUNTS` and `ROW_STATE`); `schema/registry.py` has `COLLECTIONS` and `init_db`. `schema/__init__.py` re-exports everything, so `import schema as S` works as before. Apply with `MONGO_URI=... python -m schema`.

```
reconciliations 1─* recon_runs
reconciliations 1─* recon_documents ─*┐
                                      ├─ link_id  ─► recon_links  (gstr side / books side, each optionally a group)
                                      └─ group_id ─► recon_groups
recon_documents.distinct_id ◄── recon_history.distinct_id  (history outlives generations and released months)
```

## 2. Key design choices

1. **One row per document per side.** A pair is two rows that share a `link_id`. This gives FR-10.10 (each side counts only its own documents) and FR-1.18 (each document is its own report row, tied by a Link ID).
2. **Links and groups are separate records.** A link holds `gstr` and `books` sides, and each side may point to a whole `group_id`. Delinking a set therefore restores groups as groups and single rows as single rows (FR-3.10). Unique partial indexes on `distinct_ids` where `status: active` stop a document from being linked or grouped twice (AC-1.18, FR-3.4).
3. **Result generations (`gen`).** A run writes generation N+1 beside N, then flips `reconciliations.active_gen` in one update. Users never see half-built results, and a failed run leaves the last completed result in place (FR-11.13, AC-1.5, FR-10.7). Before writing, the run copies Matched rows and user decisions forward (FR-1.11). Older generations are garbage-collected.
4. **`distinct_id` is the stable identity.** It is used for bulk search (FR-7.18), history, groups, suggestions and IMS tags, so all of them survive new generations.
5. **Natural-key unique index** on `(recon_id, gen, side, fy, buyer_gstin, supplier_gstin, doc_type, doc_no_norm, port_code)`. When a released month is added back, its rows can't be duplicated (FR-5.6).
6. **History is append-only and written in the same transaction as the change** (FR-4.5, FR-4.6). Each entry stores before and after state, plus `run_seq` for the Revert window. The app user should get only `insert` and `find` on `recon_history`, with no update or delete.
7. **Optimistic concurrency.** Every mutable record has `version`. Writers filter on it; a miss produces "Changed by …" (AC-1.10, FR-11.8).
8. **One active run per reconciliation**, enforced by a unique partial index on `recon_runs(recon_id)` where `is_active: true`, plus an `idempotency_key` (FR-11.10: one click = one run).
9. **Money is Decimal128 and periods are int YYYYMM.** The validator rejects floats (tested).
10. **IMS ITC reduction values live in the IMS module.** `recon_documents.ims.ims_record_id` points to that record, so there is one source of truth (FR-14.5).
11. **Validators run with `validationLevel: moderate`.** Pre-launch rows can still be updated while the migration rewrites them.

## 3. Requirement → schema map

| Requirement | Where |
|---|---|
| FR-1.1/1.2 Four buckets, server decides | `recon_documents.bucket` + `sub_type` (enums `Bucket`, `SubType`, `BUCKET_SUBTYPES`); `excluded_reason` for the Excluded drawer |
| FR-1.3 Match Type / ITC Action / ITC Status | `match_type`, `itc_action` (null for sales recons), `itc_status` (derived) |
| FR-1.10, D2 Revert | `recon_history.before` + `revertible` + `run_seq`; `recon_documents.last_action` for a quick check; Revert writes `reverts_history_id` |
| FR-1.12/1.27 Bulk and select-all across pages | `recon_bulk_jobs.selection` (`mode: filter` stores the filter plus `gen`) and `totals`/`failures` |
| FR-1.13, 3.19–3.21 IMS portal | `recon_documents.ims.send_status/send_error/portal_ref/gstr3b_filed/pending_blocked/is_import_of_goods`; `recon_links.ims_send_summary` ("Partly sent") |
| FR-1.22, 4.15 Accepted from, etc. | Denormalised `accepted_from / rejected_from / delinked_from / action_date` (`"not_recorded"` for legacy rows) |
| FR-1.26 Retry on the same job | `recon_reports.attempts[]` on the same `_id` |
| FR-2.2/2.3 Debit-note card | `reconciliations.settings.dn_matching` |
| FR-2.7/2.8 DN tag and system remark | `tags: ["debit_note"]`, `recon_links.pair_kind`, `system_remark` (separate from `user_remark`) |
| FR-3.1–3.5 Groups | `recon_groups` (`shared` invariants, `net_amounts`, `period` = latest member, `grouping_tag`) |
| FR-3.7 1:many / many:many | `recon_links.cardinality`, sides hold `doc_ids`/`group_id` |
| FR-3.23/3.25 Suggestions | `recon_group_suggestions` (`fingerprint` hides dismissed suggestions until their docs change; a document can be in only one open suggestion) |
| FR-3.24 Bulk grouping | `recon_groups.bulk_job_id` + `bulk_group_ref` |
| FR-4.1–4.12 History | `recon_history` (`scope`, `action_id` shared across a bulk action, `outcome`, `source`, `portal`, `changes[]` for set-up edits) |
| FR-5.x Period release | Delete the released rows from `recon_documents` (index `period_release`), dissolve the links/groups they touch (`dissolved_reason: period_released`), append to `reconciliations.released_periods`, run as a `recon_bulk_jobs` `period_release` job, write a `periods_removed` history entry. History stays, keyed by `distinct_id` |
| FR-6.x Pending for this month | `reconciliations.run_months`, `latest_run_month`; `recon_documents.matched_in`; query in `examples.base_filter`; index `pending_this_month` |
| FR-7.17/7.18 Search and bulk ID | Text index `universal_search` on `search_text`; unique `distinct_id` |
| FR-8.x IMS settled in 2B | `reconciliations.ims.lookup_2b[]` per GSTIN (runs once); `recon_documents.ims.settled_in_2b` (tag + 2B ref), `never_retag` after Unflag; `excluded_reason: settled_in_2b`; index `cross_recon_lookup` |
| FR-9.x Live report status | `recon_reports.status`; Centrifugo messages carry `_id`, `status` and `row_count` only |
| FR-10.2/10.24 Last viewed, banner | `recon_user_prefs.last_viewed_recon_id`, `intro_banner_dismissed_version` |
| FR-10.5/11.12 Run states | `reconciliations.status/status_detail/current_run_id/last_completed_run_id`; `recon_runs.steps[]` with `timeout_s` |
| FR-11.4/5.7 Clash check | Index `clash_check`; overlap is checked against `periods` (released months are no longer there) |
| FR-11.7 Recon type fixed | App rule: never `$set` `recon_type`. Optionally reject it in the update API |
| FR-11.14/11.20 Delete | Soft delete with `deleted_at`, run as a tracked `delete_recon` bulk job |
| FR-11.19 Per-GSTIN retry | `recon_runs.gstin_results[]` |
| FR-12.x Probable off | `settings.probable_match_off`; `recon_runs.probable_match_off` drives the "Probable Match: Off" tag; split pairs get `recon_links.dissolved_reason: probable_split` |
| FR-13.x Cross-year | `tags: ["different_financial_year"]`, `sub_type: date_mismatch`, `doc_date_fy` on each half, `pair_kind: different_fy` |
| Rollback until GA | `recon_documents.legacy_status` keeps the old status code |

## 4. Typical writes

- **Accept / Reject / Mark Pending / Link / Delink / Group:** one transaction. Read the row and check `version`, then update every member (pair or set) with `$inc: {version: 1}` and insert one history entry per member sharing an `action_id`. If anything fails, the whole transaction is aborted. See `examples.accept`.
- **Run:** insert `recon_runs` (`is_active: true`) → `reconciliations.current_run_id` → build `gen+1` (copy Matched rows and decisions, recompute the rest, stamp `matched_in = run_month` on new matches) → in one update set `active_gen`, `last_completed_run_id`, `run_seq+1` and `latest_run_month`, add the month to `run_months`, clear `current_run_id` → set `is_active: false`.
- **Revert:** allowed only if `last_action.revertible` and `last_action.run_seq == reconciliations.run_seq`. Restore `before` from that history entry, and write a `revert` entry pointing to it.

## 5. Operational notes

- **Replica set required:** transactions are needed for actions with history, group/link and period release.
- **Grant the app role** `insert` and `find` only on `recon_history`. Set retention to the CGST s.36 period (no TTL there).
- **Garbage-collect old generations:** delete `recon_documents` where `gen < active_gen - 1` once no report still references them.
- **Launch migration:** map old status codes to `bucket`/`sub_type`/`match_type`/`itc_action`; back-fill `matched_in` from run snapshots; write one `before_this_release` history entry per row; turn old combined sets into `recon_groups` with `origin: legacy`; drop leftover rows from removed months (EX-5.1).
- **Privacy:** history stores `user_id` only. Live messages and analytics carry IDs only.

## 6. Open points that affect the schema

| PRD question | Effect | Current shape |
|---|---|---|
| Q1: default ITC Action on system matches | Default value only | `itc_action` is nullable; the run sets it |
| Q2: which mismatch sub-type wins | `sub_type` holds the winner | `mismatch_reasons[]` keeps every reason |
| Q5: ITC Status values (AUT-10494) | Enum change | Follows the final logic: eligible / ineligible / partial_eligible |
| Q14: history retention and legacy entry | Retention policy | No TTL; `before_this_release` action exists |
| Q21: filters across devices | Possibly add `saved_filters` | Only table settings, last viewed and banner state are server-side |
| Q33: declared CN amounts | None here | Values live in the IMS module, linked by `ims_record_id` |
| FR-4.16: system events in history | Volume | Actions `system_*` exist; writing them is optional |
