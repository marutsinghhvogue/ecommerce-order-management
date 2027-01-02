# Reconciliation Revamp (Phase 1) — PRD

## 0. Cover page

| Field | Value |
|---|---|
| Title | Reconciliation Revamp (Phase 1) |
| One-line summary | Simpler, traceable reconciliation for all eight recon types: four buckets with clear actions, a new landing page, result flow and set-up page, debit-note and grouped linking, per-invoice history, clean month editing, a this-month view, better filters, safer IMS vs PR linking and actions, an option to turn off probable matching, and live report status |
| Status | Draft |
| Version | v0.4 |
| Owner (Product) | Siddharth Bhardwaj |
| Engineering lead | [Name] |
| Design lead | [Name] |
| QA lead | [Name] |
| Domain / tax reviewer | [Name] |
| Other stakeholders | Support, customer success, sales |
| Target release | [Quarter or sprint] |
| Recons covered | All eight: GSTR-2B vs PR, GSTR-2A vs PR, IMS vs PR, GSTR-6A vs PR, GSTR-8A vs PR, GSTR-1 vs Sales, E-Invoice vs Sales, GSTR-1 vs E-Way Bill. §7 shows which tasks apply to which. |
| Links | Jira epic: [AUT-8133](https://mastersindia-sols.atlassian.net/browse/AUT-8133) · Designs: [Figma or prototype link] · Detail: [PRD 1](https://claude.ai/code/artifact/1a0a223c-7b5c-419a-81af-d38b14fecc38), [PRD 4](https://claude.ai/code/artifact/5a6ad785-d3fe-4805-a218-ce03f8fb32c8), [Current Month PRD](https://claude.ai/code/artifact/bb7ac890-f897-4ba4-b162-256c14182f37), [Final Logic v2](https://claude.ai/code/artifact/699c4eb0-716e-469b-af63-b0fdaf7e82d1) · Every case: `GST_Reco_Revamp_Flow_Tracker.xlsx`, `IMS_PR_2B_Settle_UseCases.xlsx`, `2B_PR_Bucket_Download_Spec.xlsx` |
| Last updated | 29 Sep 2026 |

**How to read this PRD**
- Sections 1–7 are for everyone.
- Sections 8–13 are for the people who build, test and ship. Each of those sections has one part per task: 8.1 is task 1, 8.2 is task 2, and so on.
- IDs are stable. FR-3.4 is task 3's fourth requirement, AC-3.4 its fourth acceptance criterion, and EX-3.4 its fourth edge case.
- The scope follows epic AUT-8133 and its child tickets. The ticket map below shows where each ticket lands.

**The tasks**

| # | Task | In one line | Jira |
|---|---|---|---|
| 1 | Bucket optimisation: APIs and reports | Four buckets, one set of actions, and reports that match the screen | AUT-8044, AUT-10494, AUT-10346, AUT-10473, AUT-9349, AUT-9876, AUT-9207, AUT-9912 |
| 2 | B2B ↔ debit note linking | Link a purchase invoice to the supplier's debit note, by hand or automatically | AUT-9664 |
| 3 | Group force match | Group an invoice with its notes, by hand, from a suggestion or by bulk upload, then link the group to one document or another group | AUT-9866 |
| 4 | Audit history (manual actions) | See who changed what on every invoice, and when | AUT-9862 |
| 5 | Return period shrinking | Removing months releases their records cleanly and re-checks the rest | AUT-8943 |
| 6 | Current month filter | "Pending for this month" shows and downloads only what still needs work this month | AUT-9498 |
| 7 | Filters, search and remembered choices | Better filters and search, table settings, bulk search by ID, and lists that open the way the user left them | AUT-7343, AUT-8661, AUT-7558, AUT-9767, AUT-10345 |
| 8 | IMS vs PR linking restriction | Purchase invoices already matched in 2B vs PR are tagged and kept out of IMS linking, so IMS and 2B agree | AUT-9499 |
| 9 | Live report status (Centrifugo) | Report status updates by itself. Live status of recon execution and the rest come in phase 2 | AUT-9912 |
| 10 | Landing page and result flow | One page to find a reconciliation and open its results, with a new Summary and Ledger | AUT-8307, AUT-9773, AUT-10486, AUT-8717 |
| 11 | Set-up page | Set up, edit, schedule, run and delete reconciliations, with mistakes caught before saving | AUT-8637 |
| 12 | Turn off Probable Match | A set-up option to skip probable matching, for every recon type | AUT-10663 |
| 13 | Same invoice across financial years | An invoice that matches on everything except the year of its date is shown as a pair, not left unmatched | AUT-10362 |
| 14 | IMS vs PR actions | Set a credit note's ITC reduction where the IMS action is taken, upload from the floating bar, and follow uploads across pages | AUT-9927 |

**Ticket map (epic AUT-8133, status as of 29 Sep 2026)**

| Ticket | What it covers | Jira status | Task |
|---|---|---|---|
| AUT-7343 | Invoice type multi-select filter in every recon module | Done | 7 |
| AUT-7558 | Filter requests: several match statuses at once, supplier GSTIN dropdown, filtering source rows by result, Ledger fixes | Ready for dev | 7 |
| AUT-8044 | Bucket optimisation and Document view redesign (PRD 1) | Dev in progress | 1 |
| AUT-8307 | Landing page redesign and the View result flow (PRD 4) | Dev in progress | 10 |
| AUT-8637 | Set-up page redesign (PRD 3); its live-update part is phase 2 | Ready for dev | 11 |
| AUT-8661 | "All invoice types" option | Done | 7 |
| AUT-8717 | Loading placeholders instead of zero counts | Done | 10 |
| AUT-8943 | Return period shrinking: release removed months, re-check the rest | To do | 5 |
| AUT-9207 | Reports drawer with Generate Report and Generated Reports | Done | 1 |
| AUT-9349 | Bucket download for the revamp | On hold | 1 |
| AUT-9498 | Current-month view (Pending for this month) | Dev in progress | 6 |
| AUT-9499 | Consistent linking across IMS vs PR and 2B vs PR | Ready for dev | 8 |
| AUT-9664 | Linking B2B invoices with debit notes | Ready for dev | 2 |
| AUT-9767 | Column management and smart search | On hold | 7 |
| AUT-9773 | Landing page front end: View Results tab and Summary | Ready for dev | 10 |
| AUT-9862 | Invoice history in Document view (PRD 5) | Dev in progress | 4 |
| AUT-9866 | Group force match: one-to-many and many-to-many (PRD 2) | Ready for dev | 3 |
| AUT-9876 | Combined records in 2A vs PR reports | To do | 1 |
| AUT-9912 | Report retry on the same job, and live report status | Dev in progress | 1, 9 |
| AUT-10345 | A distinct ID per document, for bulk search and bulk actions | Ready for pre-pro | 7 |
| AUT-10346 | "Accepted from" column with a filter | To do | 1 |
| AUT-10362 | Review of the block on linking across financial years | To do | 13 |
| AUT-10473 | Filter on the "Accepted from" column (front end) | On hold | 1 |
| AUT-10486 | Summary counting rules | Dev in progress | 10 |
| AUT-10494 | ITC Status column in Document view | To do | 1 |
| AUT-10663 | Turn off Probable Match | Dev in progress | 12 |

Tickets outside the epic that this PRD also covers:
- **AUT-9927:** credit-note ITC reduction and remarks in IMS vs PR (task 14). Ready for dev; listed in the Phase 1 scope workbook.
- **AUT-10109:** Select all in bucket download (FR-1.23).
- **AUT-9708:** bulk filter by invoice ID (FR-7.18).
- **AUT-9118:** blocks removing return periods, the alternative to AUT-8943 (see §14).

The scope follows the Phase 1 scope workbook (`GST Recon Revamp Scope.xlsx`): its scope matrix sets which tasks apply to each recon type.

## 1. Summary

- **What:** fourteen changes to reconciliation, listed above, across all eight recon types.
- **For whom:** accountants and finance teams who reconcile purchases and sales against GST portal data, e-invoices and e-way bills, and the support team who helps them.
- **Why:** users can't easily see where an invoice stands or what's left this month. Common cases can't be settled in the product, the pages make simple jobs take many steps, and today's workarounds lose data.
- **What changes for them:**
  - one page to find a reconciliation and open its results
  - four buckets and one clear set of actions
  - a list of exactly what's pending this month
  - debit notes and grouped documents linked inside the product
  - every change traceable
  - set-up mistakes caught before saving
  - report status that updates by itself
- **Not included (phase 2, §7):**
  - automatic cross-type grouping and linking
  - automatic one-to-many linking
  - ITC at risk
  - the ITC % column
  - Review and Prepare Table 4
  - live status of recon execution, bulk jobs, action sync and other users' changes

## 2. Problem statement

Accountants who reconcile purchases each month can't tell at a glance which invoices still need work, especially for this month's return. The reconciliation spreads invoices across 14 buckets, and results sit behind several tabs that need a Submit. Some common cases can't be settled in the product at all: a purchase the supplier filed as a debit note, or an invoice that arrives with its credit note. An invoice that matches on everything except the year of its date stays unmatched, and loose probable matches can't be switched off. To see only this month, users remove earlier months from the reconciliation. That leaves those invoices behind, out of view, and can create duplicates later. Nobody can see who changed a row. In IMS vs PR, old purchase invoices from months with no IMS data sit as missing, or get paired with the wrong document. Users end up doing this work outside the product, credit is understated, and support explains the same workarounds again and again.

**Example:** an accountant keeps one reconciliation for the whole year. To prepare September's return, they remove April to August from the set-up. Every April–August invoice disappears from view, including ones still waiting for the supplier. When they add April back later, some invoices appear twice.

**Evidence**
- **Current-month view:** clients asked for a current-month view and download (AUT-9498).
- **Grouped linking:** clients asked to link an invoice and its credit note to a single invoice on the other side (AUT-9866).
- **Debit notes:** several clients asked to link B2B invoices with debit notes (AUT-9664).
- **IMS vs PR:** the same invoice links differently in IMS vs PR and 2B vs PR for periods before IMS data existed (AUT-9499).
- **Cross-year block:** clients keep raising invoices that match on everything but the year of the date, and sit as Not Present (AUT-10362).
- **Duplicates:** support saw duplicates in IMS vs PR after return periods were edited (AUT-8943).
- **Support:** support repeatedly explains the month-removal workaround to clients.

## 3. Current flow and why now

**How it works today**
1. The recon page has several tabs. The list of reconciliations is one tab, and Summary, Ledger and Documents are others, each with its own filters and a Submit. Documents can quietly fall back to the first run.
2. The user sets up a reconciliation in a drawer. Most mistakes surface only after saving, clash messages are generic, and a failed run can block Run now.
3. Results land in 14 buckets. Accept, Reject, Force match, Combine, Delink and Reset are spread across them, and there's no undo.
4. Invoices and notes are matched in separate jobs, so a purchase the supplier filed as a debit note ends up Missing on both sides. Linking the two by hand isn't possible either.
5. An invoice can be combined with its notes only in 2B, and a combined set can't be linked to the other side.
6. Invoices whose dates fall in different financial years never pair, even when everything else matches.
7. Probable matching always runs, and users delink the wrong pairs it makes.
8. To see this month's work, users remove earlier months. Those rows stay behind, and adding a month back can create duplicates.
9. Most filters reset when the user leaves a list. Columns can't be reordered or frozen, and there's no way to find a pasted list of documents.
10. Changes leave no readable history, only a background feed that stores new values.
11. In IMS vs PR, months without IMS data leave old purchase invoices in "Not in IMS", or paired with the wrong document.
12. Bucket reports follow the old buckets. A failed report's Retry creates a new report job, and run and report progress need a reload.
13. Bulk actions work on one page of rows at a time.
14. In IMS vs PR, a credit note's ITC reduction can only be set in the separate IMS module.

**Why now**
- **Client asks:** clients are asking for a current-month view, debit-note and grouped linking, and a fix for the cross-year block.
- **IMS vs PR tickets:** they show wrong links for months before IMS data existed.
- **Bucket rebuild:** the bucket model is being rebuilt anyway, so the pages, reports, filters and live updates can change with it.
- **Work under way:** several parts are already in development under AUT-8133.

**Strategic alignment:** [Company or quarterly goal this supports]

## 4. Impact

| For | What gets better |
|---|---|
| The user | One page to find a reconciliation and open its results. Four buckets and clear actions. This month's work without editing the reconciliation. Debit-note and grouped cases settled in the product. "Who changed this?" answered on the row. Set-up mistakes caught before saving. Report status that updates by itself. |
| The business | Fewer support tickets about removed months, wrong IMS links, cross-year invoices and hand-built current-month files. More credit matched inside the product. A stronger answer for auditors. |
| Other teams and modules | Reports, Summary, Ledger and GSTR-3B autofill all read the same data. IMS actions stay in step with the portal. Support can check a history instead of guessing. |

## 5. Goals, non-goals and success metrics

**Goals**
- A user finds a reconciliation and sees its results in one step.
- From one row, a user can tell how it got there, what they decided, and whether credit is available.
- A user can see and download exactly what's pending this month, without editing the reconciliation.
- Debit-note, invoice-with-notes and cross-year cases settle inside the product.
- Every manual change can be traced to a person and a time.
- Removing months never leaves rows behind or creates duplicates.
- IMS vs PR stops showing old invoices already settled in 2B as missing or wrongly linked.
- Report status updates without a reload.

**Non-goals**
- Changing how GSTR-3B autofill claims credit. It keeps reading 2B vs PR.
- Automatic grouping, or automatic one-to-many linking (phase 2).
- The phase 2 items listed in §7.

**Success metrics**

| Level | Metric | How we measure it | Baseline | Target | Owner |
|---|---|---|---|---|---|
| Business (north star) | Support tickets about removed months, IMS vs PR wrong links, cross-year invoices and current-month files | Support desk tags | Measure before launch | To be set after baseline | Support lead |
| Product (adoption) | Share of active reconciliations using Pending for this month | `reco_pending_filter_changed`, `reco_bucket_viewed` | Measure during pilot | To be set after baseline | Product |
| Product (adoption) | Rows settled by debit-note, group or cross-year links | Run summary, `reco_action_taken` | Measure during pilot | To be set after baseline | Product |
| Product (adoption) | Results opened straight from View Results | `reco_view_results_opened` | Measure during pilot | To be set after baseline | Product |
| Product (adoption) | Active users who open History | `reco_history_opened` | Measure during pilot | To be set after baseline | Product |
| Quality (health) | Failed actions, runs and reports | `reco_action_failed`, `reco_run_finished`, `reco_report_finished` | Measure before launch | To be set after baseline | Engineering |
| Quality (health) | Live-update drops | `reco_live_disconnected` | Measure during pilot | To be set after baseline | Engineering |

## 6. Users, stories and flow

**Users**

| Type | Who | What they need from this |
|---|---|---|
| Primary | Accountant or tax executive who reconciles purchases each month | To see what's pending, act fast, and trust the numbers |
| Secondary | Finance manager or reviewer | To check what was claimed, and who changed what |
| Admin | Person who sets up and schedules reconciliations for the team | Set-ups that are hard to get wrong, and control over who can do what |
| Internal | Support team | To understand a client's reconciliation without guessing |
| External | Auditor, through the client | A record of who did what, and when |

**User stories**
1. As an accountant, I want four buckets with clear actions, and reports that match the screen, so that I know where every invoice stands.
2. As an accountant, I want my purchase invoices linked to the supplier's debit notes, so that I don't settle them by hand.
3. As an accountant, I want to group an invoice with its notes and link the group, by hand, from a suggestion or by bulk upload, so that one-to-many cases settle in the product.
4. As a finance manager, I want each invoice's history, so that I can see who changed what and when.
5. As an accountant, I want to take months out of a reconciliation without leaving anything behind, so that my numbers stay right.
6. As an accountant, I want to see and download only what's pending this month, so that I can prepare this month's return.
7. As an accountant, I want strong filters and search, and lists that remember my choices, so that I find what I need fast.
8. As an IMS vs PR user, I want old invoices already settled in 2B kept out of linking, so that they don't pair with the wrong document.
9. As any user, I want report status to update by itself, so that I know when my file is ready without reloading.
10. As an accountant, I want to open a reconciliation's results in one click, so that I don't hunt through tabs.
11. As an admin, I want set-up mistakes caught before I save, so that runs don't fail later.
12. As an accountant, I want to turn off probable matching, so that I only see exact matches and my own links.
13. As an accountant, I want an invoice that matches on everything but its year shown as a pair, so that I can decide on it.
14. As an IMS vs PR user, I want to set a credit note's ITC reduction where I take the IMS action, so that I don't switch to the IMS module.

**User flow**
1. Open the recon page. Configuration lists the reconciliations and remembers my filters. View Results opens where I left off.
2. Set up or edit a reconciliation: add months, turn on debit-note matching, turn off probable matching if I want.
3. Run it. The status shows on the list.
4. Open the result: Summary, then Ledger or Documents with All, Matched, Mismatch, Missing and the Excluded drawer. Pending for this month is on.
5. Act on rows: Accept, Reject, Mark Pending, Delink, Revert, Group, Link. Counts update at once.
6. Open a row's History to check what happened.
7. Download a bucket report, or the current-month file, from Reports.

```mermaid
flowchart LR
  A[Configuration: recon list] --> B[Set up or edit]
  B --> C[Run]
  C --> D[View Results: Summary]
  D --> E[Documents or Ledger]
  E --> F[Act: Accept, Reject, Pending, Delink, Revert, Group, Link]
  F --> G[History]
  E --> H[Reports]
```

Flowchart / prototype: [link]. The step-by-step journey is in the Journey sheet of `GST_Reco_Revamp_Flow_Tracker.xlsx`.

## 7. Scope

**In scope**

| Priority | Item |
|---|---|
| Must have | All fourteen tasks, with the Must requirements in §8 |
| Should have | The Should requirements in §8, for example the report row layout, reconciliation-level history and the pre-run check |
| Could have | System events in history, and Ledger counting a cross-GSTIN linked set once |

**Which recons each task covers**

"Purchase recons" are 2B, 2A, IMS, 6A and 8A vs PR. "Sales recons" are GSTR-1 vs Sales, E-Invoice vs Sales and GSTR-1 vs E-Way Bill.

| Task | 2B vs PR | 2A vs PR | IMS vs PR | 6A vs PR | 8A vs PR | GSTR-1 vs Sales | E-Invoice vs Sales | GSTR-1 vs E-Way Bill |
|---|---|---|---|---|---|---|---|---|
| 1 Bucket optimisation | Yes | Yes | Yes | Yes | Yes | Yes, without ITC columns | Yes, without ITC columns | Yes, without ITC columns |
| 2 B2B ↔ debit note linking | Yes | Manual link only (to confirm, §14) | Yes | No | No | No | No | No |
| 3 Group force match | Yes | Yes | Yes | No | No | No | No | No |
| 4 Audit history | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 5 Return period shrinking | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 6 Current month filter | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 7 Filters, search and remembered choices | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 8 IMS vs PR linking restriction | No | No | Yes | No | No | No | No | No |
| 9 Live report status | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 10 Landing page and result flow | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 11 Set-up page | Yes | Yes | Yes, with IMS data fetch | Yes | Yes | Yes | Yes | Yes |
| 12 Turn off Probable Match | Yes | Yes | Yes | Yes | Yes | Yes | Yes | Yes |
| 13 Same invoice across financial years | Yes | Yes | Yes | Already pairs today | Already pairs today | Already pairs today | Already pairs today | Already pairs today |
| 14 IMS vs PR actions | No | No | Yes | No | No | No | No | No |

**Phase 2 (not in this PRD)**

| Stage | Item | What it does | Recons |
|---|---|---|---|
| Force match | Cross invoice-type grouping and auto-linking | Groups and links invoices of different types automatically; users do it by hand today | 2B, 2A, IMS |
| Force match | One-to-many auto-linking | Makes one-to-many links automatically, with logic built after data analysis (§14, A4) | 2B, 2A, IMS |
| Detailed view | ITC at risk | Shows the credit at risk on the relevant invoices, so users act before it lapses | 2B |
| Detailed view | ITC % column | Shows each invoice's share of ITC | 2B |
| Review | Review and Prepare Table 4 | The optional step after Detailed view that prepares GSTR-3B Table 4 | 2B |
| Common | Live status of recon execution (Centrifugo) | Live run status, replacing the progress bar, plus live bulk jobs, action sync and other users' changes on open screens | All |


**Needs analysis before it's built:** probable match criteria, invoice number and date mismatch settings, their priority, and one-to-many linking. These are listed in §14.

**Assumptions and constraints**
- Clients keep one reconciliation per financial year and extend it month by month.
- GSTR-2B, GSTR-2A, GSTR-6A, GSTR-8A, IMS, GSTR-1, e-invoice and e-way bill data keep coming from today's fetches.
- IMS actions follow the portal's rules:
  - Pending is blocked where the portal blocks it.
  - Import-of-goods rows can't be rejected.
  - Actions lock once GSTR-3B is filed.
- GSTR-3B autofill keeps reading 2B vs PR only.
- Backend builds and owns live updates (Centrifugo); screens subscribe and render them. In phase 1 they carry report status only.
- Existing rows move to the new model at launch without losing data (§13).

## 8. Functional requirements

In each table, *vs today* says whether the requirement works this way already (**Keep**), works differently today (**Change**), or doesn't exist yet (**New**).

*Applies to* uses these names:
- **All:** all eight recon types.
- **Purchase:** 2B, 2A, IMS, 6A and 8A vs PR.
- **Sales:** GSTR-1 vs Sales, E-Invoice vs Sales and GSTR-1 vs E-Way Bill.
- Otherwise the named recons, for example **2B, IMS**.

Sales recons keep today's action buttons and labels, and have no ITC columns (FR-1.29).

**Designs:** [Figma or prototype link for every screen, including empty, loading and error states]

### 8.1 Bucket optimisation: APIs and reports

In short: four buckets, one set of actions, and reports that match the screen. The matching logic and where each action sends an invoice stay as today; today's buckets are simply merged into the new ones (FR-1.30). Tickets: AUT-8044, AUT-10494, AUT-10346, AUT-10473, AUT-9349, AUT-10109, AUT-9876, AUT-9207, AUT-9912.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-1.1 | Show four buckets — All, Matched, Mismatch and Missing — with the "Excluded from Reconciliation" drawer beside them. Matched holds Exact match, Rule match, Accepted and Forced match rows. Mismatch holds Tax, Invoice no., Date and Probable mismatches. Missing holds documents found on one side only, for example "Missing in 2B" and "Missing in PR", or "Missing in GSTR-1" and "Missing in Sales". All lists every row except Excluded ones. | Must | Change | All | 14 buckets today |
| FR-1.2 | The server decides each row's bucket, and every screen, count and report uses that one rule. | Must | Change | All | The screen sends the status codes for each bucket today (`matchStatusForDifferentBucket`, RecoConst.tsx) |
| FR-1.3 | Every row shows Match Type. In purchase recons, rows also show ITC Action (Accept, Reject or Pending; IMS vs PR adds No action) and ITC Status (Eligible, Ineligible or Partial Eligible). ITC Status is worked out from the data, never typed. | Must | Change | All | `getItcElg` (process_reco_utils.py); 2B also reads the GSTR-2B ITC-availability flag. AUT-10494 lists different ITC Status values; see §14 |
| FR-1.4 | Actions show only where the table below this one allows them. | Must | Change | All | Actions are spread across 14 buckets today |
| FR-1.5 | Accept on a Mismatch or Missing row moves it to Matched as Accepted, with ITC Action Accept. A one-sided Missing row can be accepted on its own. On a Matched row, Accept shows only while ITC Action is Pending, and changes only the ITC Action. | Must | Change | All | `reconcile/actions/accept.py` overwrites the status today |
| FR-1.6 | Reject on a Mismatch or Missing row moves it to Excluded with the reason "User rejected". Reject isn't offered on Matched rows. | Must | Change | All | `reject.py`; rejected rows have their own bucket today |
| FR-1.7 | Mark Pending sets ITC Action to Pending and never moves the row. | Must | New | All | — |
| FR-1.8 | Delink sends both halves of a pair, or a single row's own side, to Missing, with ITC Action Pending. | Must | Change | All | `delink.py` |
| FR-1.9 | Find Match / Link joins two Missing rows into Matched as Forced match. It's offered only in Missing. | Must | Change | All | `force_match.py`; linked rows have their own bucket today |
| FR-1.10 | Revert undoes the last Accept, Reject, Mark Pending or Link on a row, one step per click, until the next run. Delink, Group and Ungroup can't be reverted. | Must | New | All | Reads the "before" state from history (§8.4) |
| FR-1.11 | A re-run keeps Matched rows as they are, Match Type and ITC Action included, and rows the user rejected stay in Excluded. Mismatch and Missing are worked out again. | Must | Keep | All | Runs read only rows that are still due (process_reco_utils.py) |
| FR-1.12 | A bulk action applies to every selected row that can take it. The rest are listed with the reason, and only the rows that pass change. | Must | Change | All | Some bulk updates touch failed rows today |
| FR-1.13 | In IMS vs PR, Accept, Reject, Mark Pending and Revert are also sent to IMS on the GST portal. Pending is hidden where the portal blocks it, and Reject is hidden on import-of-goods rows. Purchase-only rows change the reconciliation only. All four actions lock once the period's GSTR-3B is filed. | Must | Change | IMS | `update_bulk_status_util` (gst_ims/utils.py) |
| FR-1.14 | Excluded rows are left out of bucket counts, Summary, downloads and every report. | Must | Change | All | Rejected and Non Reconcile rows are counted and exported today |
| FR-1.15 | Summary and bucket counts use the same four buckets, groups and linked sets included (2A too). They change straight after the user's own action, without a reload. | Must | Change | All | The 2A Summary map drops grouped and linked rows (v2/overview/constant.py) |
| FR-1.16 | Filters for Match Type, ITC Action and ITC Status work together with document type, date and amount ranges, and search, inside the chosen bucket. Filtering and paging run on the server. | Must | Change | All | — |
| FR-1.17 | Each bucket (All, Matched, Mismatch, Missing) has one report: a single sheet with every invoice type the user picked and the current filters, using the screen's columns and titles. Invoice, note and bill-of-entry numbers and dates share one set of columns. | Must | Change | All | `RecoReportGenerator` makes one sheet per invoice type today. AUT-9349 (on hold) planned one sheet per type; see §14 |
| FR-1.18 | In a report, each document is its own row, marked with its Source (GSTR-2B or purchase register) and a Link ID that ties a pair together. Differences show on the GSTR row only. *To confirm* | Should | Change | All | Layout in `2B_PR_Bucket_Download_Spec.xlsx` |
| FR-1.19 | ITC Status and ITC Action columns appear in 2B vs PR and IMS vs PR reports. *To confirm for 2A, 6A and 8A* | Should | Change | 2B, IMS | — |
| FR-1.20 | Large reports build in the background and notify the user. Each report shows which run it came from and when it was made. | Should | Change | All | — |
| FR-1.21 | The match status guide explains every label in plain words, and maps today's statuses to the new ones. | Should | Change | All | — |
| FR-1.22 | An "Accepted from" column shows the bucket and sub-type each accepted row came from, for example "Mismatch · Tax mismatch". It can be filtered, and it's in the reports. | Must | New | All | AUT-10346, AUT-10473; read from history (§8.4) |
| FR-1.23 | The bucket download's invoice-type picker lists only the types present in that bucket, and has Select all. | Must | Change | All | AUT-9349, AUT-10109 |
| FR-1.24 | 2A vs PR reports include grouped (combined) records, as 2B reports do. | Must | Change | 2A | AUT-9876 |
| FR-1.25 | Reports are generated from the Reports drawer. It has a Generate Report tab and a Generated Reports tab, keeps the chosen filters after a report is scheduled, and gives a bell notice with Download when a report is ready. | Must | Keep | All | Delivered in AUT-9207 and AUT-9843 |
| FR-1.26 | Retry on a failed report runs the same report job again, with the same ID, instead of creating a new one. The retry history is kept. | Must | Change | All | AUT-9912; Retry creates a new job today |
| FR-1.27 | Select all selects every row that matches the current filters, across all pages, and the bulk bar shows the selected count. Changing a filter clears the selection and says so. | Must | New | All | Scope matrix row 21 |
| FR-1.28 | The bulk bar sits in the same fixed place on every recon screen, and offers only the actions that fit the selection. | Must | Change | All | — |
| FR-1.29 | Sales recons keep their action buttons with today's labels, and add Revert. They have no ITC columns. Each action sends an invoice where it goes today (FR-1.30). | Must | Change | Sales | Labels as on today's sales recon screens |
| FR-1.30 | Matching logic, and where each action sends an invoice, don't change. Today's buckets are merged into the new ones (table below), so an action lands the invoice in the new bucket that holds its old destination. For example, Accept on a Mismatch row sends it to Accepted records, as today; Accepted records is now part of Matched, so the row shows in Matched. The new matching features in tasks 2, 12 and 13 are the only additions. | Must | Keep | All | Keep today's action code; map old bucket codes to the new buckets on the server (FR-1.2) |

**Which actions show where**

| Bucket | Accept | Reject | Mark Pending | Delink | Group / Ungroup | Find Match / Link | Revert |
|---|---|---|---|---|---|---|---|
| Matched | Only while ITC Action is Pending | No (delink first) | Yes, stays | Yes, both halves to Missing | No | No | After a revertible action |
| Mismatch | Yes, to Matched as Accepted | Yes, to Excluded | Yes, stays | Yes, both halves to Missing | No | No | After a revertible action |
| Missing | Yes, to Matched as Accepted | Yes, to Excluded | Yes, stays | No | Group; Ungroup on grouped rows | Yes, to Matched as Forced match | After a revertible action |
| Excluded (user rejected) | No | No | No | Only after a re-run, to Missing | No | No | Until the next run |
| Excluded (system) | No | No | No | No | No | No | No |

**Where today's buckets go**

| Today's bucket | Now part of |
|---|---|
| Matched | Matched (Exact match or Rule match) |
| Accepted records | Matched (Accepted) |
| Linked invoice | Matched (Forced match) |
| Mismatched | Mismatch, by reason |
| Invoice no. & date mismatch | Mismatch (Invoice no. mismatch or Date mismatch) |
| Probable match | Mismatch (Probable match) |
| Not in PR, Not in 2B (2A, IMS, Sales, GSTR-1…) | Missing |
| Combined records | Missing (grouped) |
| Rejected records | Excluded (User rejected) |
| Non Reconcile | Excluded (system reason) |
| Purchase register or sales register, and the GSTR-side list | Stay as source views of each side's rows |

### 8.2 B2B ↔ debit note linking

In short: a purchase invoice can be linked to the supplier's debit note by hand or in bulk, and the run can also try debit notes automatically, using fields the user picks. Ticket: AUT-9664.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-2.1 | When a purchase invoice finds no B2B match, the run tries an exact match against the supplier's debit notes in GSTR-2B (or IMS). | Must | New | 2B, IMS | Invoices and notes run as separate parallel jobs today (reco_job_flow.py), so they're never compared. AUT-9664 asked for manual linking only; this automatic pass is the newer design (§14) |
| FR-2.2 | A set-up card, "Match purchase invoices with supplier debit notes", turns this on. It's off by default, saved per reconciliation, applies from the next run, and is separate from Accept rules. | Must | New | 2B, IMS | A new setting, not "combine B2B and notes" |
| FR-2.3 | On the card, the user ticks what must agree: supplier name, invoice number = note number, invoice date = note date, tax amount and taxable value. Tax amount and taxable value each take a ₹ buffer, default 0. Supplier GSTIN and buyer GSTIN are always on. Reverse charge is always on in 2B vs PR, and isn't shown in IMS vs PR. Ticked by default: invoice date, tax amount and taxable value. | Must | New | 2B, IMS | 2B exact matching checks reverse charge (process_reco_2b.py); reverse-charge invoices never enter IMS vs PR |
| FR-2.4 | Only the supplier's debit notes are tried, amended ones included; credit notes never are. Superseded notes stay in Excluded. | Must | New | 2B, IMS | — |
| FR-2.5 | Matching runs in this order: B2B exact, then notes exact, then this debit-note pass, then the looser passes (invoice number, probable). *To confirm* | Must | New | 2B, IMS | — |
| FR-2.6 | If two debit notes fit one invoice, the one with the same number wins. If neither has it, nothing matches and both stay in Missing. | Must | New | 2B, IMS | Ties pair by row order today |
| FR-2.7 | A match lands in Matched as Exact match, with a "Debit note" tag. No auto-accept rules apply in this pass. | Must | New | 2B, IMS | — |
| FR-2.8 | When the number row isn't ticked and the numbers differ, the pair still matches, and a system remark says so. The remark has its own column and never changes the user's Remarks. | Must | New | 2B, IMS | User remarks are cut short and overwritten on save today (reconcile/views.py) |
| FR-2.9 | Accept, Reject, Delink and Revert work on these rows, finding each half by its own fields. | Must | Change | 2B, IMS | Today the purchase half is looked up with the note's field names (accept.py, reject.py, delink.py) |
| FR-2.10 | Turning the setting off keeps matches already made; later runs stop trying debit notes. Changing the ticks applies from the next run, to open rows only. | Must | New | 2B, IMS | — |
| FR-2.11 | The card can't be saved without at least one amount row and either the date or the number row. A buffer can't be negative. *To confirm* | Should | New | 2B, IMS | — |
| FR-2.12 | Tax is compared head by head (IGST, CGST, SGST, cess) within the tax buffer. The buffers are separate from the reconciliation's tolerances. Numbers ignore case and leading zeros. Supplier name ignores case, spaces and punctuation, and starts unticked. Place of supply isn't checked. *To confirm* | Should | New | 2B, IMS | No matching pass compares supplier names today |
| FR-2.13 | ITC Action on these matches starts the same as on other system matches. *To confirm* | Should | New | 2B, IMS | Depends on open question 1 in §14 |
| FR-2.14 | Reports add a "GSTR document type" column: invoice or debit note. | Should | New | 2B, IMS | — |
| FR-2.15 | The user can link a purchase invoice and a supplier's debit note by hand, one pair at a time or in bulk. Find Match lists the supplier's debit notes for an invoice, and invoices for a debit note. The pair lands in Matched as Forced match. | Must | Change | 2B, 2A, IMS | AUT-9664: add a mixed-family entry to `COMBINE_CONFIG` and drop `invoice_type` from its equality check; Find Match lists one document family today (`autoGetInvoiceData`) |

### 8.3 Group force match

In short: group an invoice with its notes, by hand, from a suggestion or by bulk upload, then link the group to one document or to another group, in 2B vs PR, 2A vs PR and IMS vs PR. Ticket: AUT-9866. That ticket lists IMS vs PR, suggested groups and bulk-upload grouping as later work; this PRD includes all three.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-3.1 | Groups are made from Missing, on one side, with at least one invoice and at least one credit or debit note from the same run. A group shows in Missing as one row, tagged "Grouped in GSTN data" or "Grouped in PR data" in the Grouping column, until it's linked, accepted, rejected or ungrouped. | Must | Keep (2B), Change (2A, IMS) | 2B, 2A, IMS | Combined records (`combineInvoice`, reconcile/v2/views.py) is 2B only today; sets are saved as completed |
| FR-3.2 | Every document in a group has the same supplier GSTIN, buyer GSTIN, place of supply, reverse charge and ITC eligibility. In 2A, ITC eligibility is checked on purchase-side groups only. In IMS vs PR, it's judged from line items on both sides (to confirm). | Must | Change | 2B, 2A, IMS | Only the GSTINs are checked today; GSTR-2A has no ITC-availability flag |
| FR-3.3 | A group shows net amounts: invoices and debit notes add, credit notes subtract, in totals and line items. | Must | Change | 2B, 2A, IMS | Today notes subtract only in all-note sets, and only in totals |
| FR-3.4 | A document can be in only one group, groups can't contain groups, and groups survive re-runs. | Must | Keep | 2B, 2A, IMS | — |
| FR-3.5 | A group takes its latest document's period. Notes from later months are allowed, and for Pending for this month the set counts in the month it's linked. | Must | Keep | 2B, 2A, IMS | — |
| FR-3.6 | Find Match on a group shows the other side's Missing single rows and groups. | Must | Change | 2B, 2A, IMS | Find Match works on single rows only today |
| FR-3.7 | Link supports one-to-many (a single row with a group) and many-to-many (a group with a group). The linked set shows as one Forced match row with both sides' net totals and a list of its documents. | Must | New | 2B, 2A, IMS | Reuse the linked-row writer in `CombineForceMatch` (force_match.py), which already handles IMS |
| FR-3.8 | Linking is the user's judgement. Amounts aren't compared between the sides (no block, no warning), and supplier or buyer GSTIN may differ across the link. Inside a group, they must still match. | Must | Keep | 2B, 2A, IMS | No amount check or cross-side GSTIN check today |
| FR-3.9 | Accepting a group without linking it moves it to Matched as Accepted, still grouped. Rejecting it moves the whole set to Excluded as "User rejected". | Must | Keep | 2B, 2A, IMS | Accept and Reject already work on a whole set |
| FR-3.10 | Delink on a linked set returns each side as it was before the link: groups stay groups, and single rows stay single. | Must | Change | 2B, 2A, IMS | Delink splits everything into single rows today |
| FR-3.11 | Ungroup on a group in Missing returns its documents as single rows. It's today's undo, renamed. | Must | Keep | 2B, 2A, IMS | Undo in `delink.py` |
| FR-3.12 | Revert can undo a Link, but not Group, Ungroup or Delink. | Must | New | 2B, 2A, IMS | — |
| FR-3.13 | Group, Link, Delink and Ungroup each save completely or not at all. The lock is taken before the checks, a row must still be in Missing, and only this reconciliation's documents count. Group and Link are blocked while a run is going. *To confirm* | Must | Change | 2B, 2A, IMS | Today: separate writes, the lock comes after the checks, and the member check looks across reconciliations |
| FR-3.14 | In 2A vs PR, group-to-group links are allowed, and the one-step group-and-link keeps its current 2A limit. Accept on a group follows the supplier-filing rule. | Must | New | 2A | 2A blocks several documents on both sides (force_match.py); supplier-filing check in accept.py |
| FR-3.15 | Cross-GSTIN links get a "Supplier GSTIN Mismatch" or "Buyer GSTIN Mismatch" tag, as probable matches do. *To confirm* | Should | Change | 2B, 2A, IMS | Manual links get no tag today |
| FR-3.16 | The Link picker also lists purchase entries with no GSTIN. *To confirm* | Should | Change | 2B, 2A, IMS | Blank GSTINs are left out of the picker today |
| FR-3.17 | Groups made before this release can be linked as they are. *To confirm* | Should | New | 2B | — |
| FR-3.18 | Ledger counts a cross-GSTIN linked set once, under the GSTR document's GSTIN. *To confirm* | Could | Change | 2B, 2A, IMS | Each half counts under its own GSTIN today |
| FR-3.19 | In IMS vs PR, an action on a group or linked set (Accept, Reject, Mark Pending, Revert) is sent to the portal separately for each GSTR-side document, and each document's result is shown. Purchase documents send nothing. | Must | New | IMS | `update_bulk_status_util` once per document |
| FR-3.20 | If the portal refuses the action for some documents in a set, the set shows "Partly sent". The refused documents keep their earlier action, with the portal's reason, and only they are retried. | Must | New | IMS | — |
| FR-3.21 | Portal rules apply to every document in a set. If any document can't take the action (Pending blocked by the portal, Reject on import of goods, or GSTR-3B filed), the action is refused for the whole set, naming the document and the reason. *To confirm* | Must | New | IMS | — |
| FR-3.22 | Purchase invoices tagged as settled in 2B (§8.8) can't be grouped or linked. | Must | New | IMS | — |
| FR-3.23 | Suggested groups: in Missing, the system suggests likely groups. A suggestion is an invoice plus the same supplier's credit or debit notes whose net amount equals one Missing document on the other side, within tolerance. The user reviews it and chooses Group and link, or dismisses it. Nothing changes until the user confirms. *Rules to confirm (§14, A4)* | Must | New | 2B, 2A, IMS | — |
| FR-3.24 | Grouping by bulk upload: the bulk force-match file gains a Group ID column. Rows with the same Group ID on one side form a group, which is linked to the rows with that Group ID on the other side. Each group is checked like a manual Group and Link, and an error file lists the rows that failed. | Must | Change | 2B, 2A, IMS | Today each row pairs one GSTR document with one purchase document (`BulkForceMatchOp`, reco_jobs/actions/force_match.py) |
| FR-3.25 | Suggestions follow the same rules as manual groups (FR-3.2) and never include documents tagged as settled in 2B. Each document appears in one suggestion at most, and a dismissed suggestion isn't shown again unless its documents change. *To confirm* | Should | New | 2B, 2A, IMS | — |

### 8.4 Audit history (manual actions)

In short: every manual change on an invoice is recorded, and anyone who can open the reconciliation can read it. Ticket: AUT-9862.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-4.1 | Every manual action on a document is recorded: Accept, Reject, Mark Pending, Link, Delink, Group, Ungroup, Revert, remark edits, the GSTR-3B period override, and IMS portal actions with the portal's reply. | Must | Change | All | Today: one background event per bulk job, new values only, errors ignored (`send_audit_trail_to_kafka_async`, core/audit.py) |
| FR-4.2 | Each entry shows when it happened, who did it, and what happened. It also shows before and after for bucket, Match Type, ITC Action and ITC Status; the other documents involved; any remark or reason; and where it came from (screen, bulk file or action sync). | Must | New | All | — |
| FR-4.3 | One action on many documents writes an entry on each document, all sharing one action ID. | Must | Change | All | — |
| FR-4.4 | A History icon on every row opens a side drawer, newest first, without leaving the page. A link's or group's entries show together, with links to the other documents. | Must | New | All | No history screen today |
| FR-4.5 | Nobody, admins included, can edit or delete an entry. A correction is a new entry. | Must | New | All | — |
| FR-4.6 | Each entry is saved in the same step as the change it records. If either fails, both fail. | Must | Change | All | — |
| FR-4.7 | Revert takes the "before" state from the row's last user entry. The Revert itself is recorded, pointing to the entry it undid. | Must | New | All | — |
| FR-4.8 | Anyone who can open the reconciliation can see its history. | Must | New | All | — |
| FR-4.9 | The organisation-wide audit feed keeps receiving events as today. | Must | Keep | All | Kafka feed |
| FR-4.10 | Failed attempts are recorded as failed, with the reason. | Should | Change | All | — |
| FR-4.11 | Reconciliation history lists: set-up changes (one entry per setting, with before and after); runs requested, finished, failed or cancelled; deletes and restores; reports; action sync; and bulk jobs. It opens from the result header and from the list's row menu. | Should | Change | All | — |
| FR-4.12 | History can be filtered by date, user, action and source. Users with the download permission can download it, all or filtered. | Should | New | All | — |
| FR-4.13 | History covers the document's whole life in the reconciliation, survives exclusion and restore, and is kept at least for the GST record-keeping period, including for deleted reconciliations. *To confirm* | Should | New | All | CGST Act, Section 36 |
| FR-4.14 | At launch, each existing row gets one "Before this release" entry built from today's fields. *To confirm* | Should | New | All | — |
| FR-4.15 | The row columns Accepted from, Rejected from, De-linked from and Action date read from history. | Should | Change | All | Feeds FR-1.22 |
| FR-4.16 | System changes are recorded too: matched by a run, moved on a re-run, excluded by an amendment, changed or removed at source, and the 180-day flag (2B). *To confirm for this phase* | Could | New | All | — |

### 8.5 Return period shrinking

In short: a user can take months out of a reconciliation. Those months' records are released cleanly and the rest is re-checked, so nothing is left behind or duplicated. Ticket: AUT-8943. The linked AUT-9118 would block removal instead; see §14.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-5.1 | Months can be added or removed, on the GSTR side or the purchase register side, whenever no run is queued or running. Added months are picked up on the next run. | Must | Keep | All | Editing only rewrites the saved periods today (reconcile/v2/views.py) |
| FR-5.2 | When months are removed, their records are released. They leave this reconciliation's buckets, Excluded drawer, counts, Summary, Ledger and reports, and never linger as hidden rows. | Must | Change | All | Today the removed months' rows stay in the recon collections, out of view and never matched (AUT-8943) |
| FR-5.3 | The months that stay are re-checked. A pair, group or linked set with a document in a removed month is broken, and its documents in the kept months go back to Missing as single rows, with ITC Action Pending. Rows wholly inside the kept months keep their state, as on a re-run. | Must | New | All | — |
| FR-5.4 | Before saving, the user sees what the removal will do and must confirm: how many documents are released, how many pairs break, and how many manual actions are lost. The message suggests Pending for this month for narrowing the view without removing anything. | Must | New | All | — |
| FR-5.5 | Once the change is saved, the reconciliation re-runs for the kept months, and the run's status shows on the list as usual. *To confirm* | Must | New | All | — |
| FR-5.6 | A released month that's added back later is loaded fresh, with no duplicates of earlier rows. | Must | Change | All | Support saw duplicates in IMS vs PR after period edits (AUT-8943) |
| FR-5.7 | Released months are free for another reconciliation, so the clash check no longer counts them. | Must | New | All | — |
| FR-5.8 | The change is recorded in the reconciliation's history, with the months before and after and the counts released (§8.4). Released documents' own history entries are kept. | Must | New | All | — |
| FR-5.9 | The server applies the same release and re-check to edits made through the API. | Must | New | All | — |
| FR-5.10 | The period limit and the clash check (same recon type, a shared GSTIN, overlapping months) still apply on edit. | Must | Keep | All | The `createJob` overlap check also runs on edit |
| FR-5.11 | If a removed month's GSTR-3B is already filed, the confirmation warns that this reconciliation will no longer show what was claimed for it. *To confirm* | Should | New | All | — |

### 8.6 Current month filter: Pending for this month

In short: one switch that narrows every screen, count and download to what still needs work this month. Ticket: AUT-9498.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-6.1 | "Pending for this month" is a global filter. It applies to All, every bucket, Summary, Ledger and downloads, and every count follows it. | Must | New | All | — |
| FR-6.2 | It appears, on by default, once the reconciliation has run in at least two different months. The system records each reconciliation's run months. | Must | New | All | — |
| FR-6.3 | "This month" is the reconciliation's latest run month, and the filter names it, for example "Pending for this month: Sep 2026". When that month is behind the calendar, a note says the filter follows the latest run month and suggests adding the new month. | Must | New | All | — |
| FR-6.4 | It shows every Mismatch and Missing row (carried forward or new), rows matched this month, and earlier matches whose ITC Action is still Pending. It hides earlier matches whose ITC Action is Accept: exact, rule, accepted and forced. | Must | New | All | — |
| FR-6.5 | Every matched row carries a "Matched in" month on both halves. It's set to the latest run month when the run matches the row, or when a user accepts or links it. | Must | New | All | Rows store a time, not a month, today |
| FR-6.6 | Delink clears the month, so both rows go back to Missing and show again. Linking again sets the current month. Revert puts back the month the row had before. | Must | New | All | — |
| FR-6.7 | An amendment (for example a B2BA) reconciles as a new row in its month, and the original goes to Excluded as "Amendment superseded". | Must | Keep | All | — |
| FR-6.8 | A download with the filter on is the current-month file, with exactly the rows on screen. | Must | New | All | — |
| FR-6.9 | At launch, "Matched in" is filled once for existing rows: system matches from the run that matched them, and user actions from the last run before the action. A matched row with no month stays visible. *To confirm* | Must | New | All | Each run keeps a copy of the set-up |
| FR-6.10 | In IMS vs PR, earlier matches with ITC Action "No action" (deemed accepted) are hidden, like Accept. *To confirm* | Should | New | IMS | — |
| FR-6.11 | Documents shows "Matched in" as a column. *To confirm* | Should | New | All | — |
| FR-6.12 | Business units, document type and period narrow the list inside the filter. Turning the filter off shows the whole reconciliation, and changes only the user's own view. | Should | New | All | — |

### 8.7 Filters, search and remembered choices

In short: strong filters and search, table settings, bulk search by ID, and lists that open the way the user left them. Tickets: AUT-7343, AUT-8661, AUT-7558, AUT-9767, AUT-10345.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-7.1 | The reconciliation list reopens with the user's last filters: business units, financial year, status and search. | Must | Change | All | The list keeps nothing today |
| FR-7.2 | Changing page or rows per page keeps the recon type and every filter. | Must | Change | All | A rows-per-page change drops the recon type today |
| FR-7.3 | Documents reopens on the user's last bucket, sub-type, document type, filters, sort and rows per page for that reconciliation. | Must | Change | All | Only the run is kept today, and only for the browser tab |
| FR-7.4 | Summary and Ledger keep remembering the last filters for each run. | Must | Keep | All | Stored per run in the browser (OverviewFilter.tsx, LedgerFilter.tsx) |
| FR-7.5 | Moving between Summary, Documents and Ledger keeps the shared filters, and coming back to Documents keeps the bucket. | Must | Change | All | — |
| FR-7.6 | "Clear filters" returns the view to its defaults. | Must | New | All | — |
| FR-7.7 | Opening a shared link shows the link's view, not the remembered one. | Must | New | All | — |
| FR-7.8 | A remembered value that no longer applies — a GSTIN the user lost access to, or a bucket or column that no longer exists — is dropped quietly, and the default is used. | Must | New | All | Covers saved views from the 14-bucket model |
| FR-7.9 | Choices are remembered per user and per reconciliation in the user's browser, as Summary and Ledger do today. *To confirm whether they should follow the user across devices* | Should | Change | All | — |
| FR-7.10 | The Pending for this month on/off choice is remembered until a new month is run; then the filter turns on again. *To confirm* | Should | New | All | — |
| FR-7.11 | Table settings (show, hide, order and freeze columns) are saved per user. *To confirm: AUT-9767 says for the session* | Should | Change | All | The column picker saves to the browser today |
| FR-7.12 | Invoice type is a multi-select filter in every recon module, with an "All invoice types" choice, and each bucket shows the selected types in one table. | Must | Keep | All | Delivered in AUT-7343, AUT-9084 and AUT-8661 |
| FR-7.13 | The match status filter (Match Type and sub-type) takes several values at once, in Documents and in Ledger. | Must | Change | All | AUT-7558 |
| FR-7.14 | Supplier GSTIN has a dropdown filter, like buyer GSTIN. Searching it works by GSTIN as well as by supplier name, in Documents and in Ledger. | Must | Change | All | AUT-7558; Ledger's supplier picker searches by name only today |
| FR-7.15 | When All is narrowed to purchase register rows or GSTR rows, the user can filter by several match results at once. | Must | Change | All | AUT-7558, for today's separate Purchase and GSTR-2B lists |
| FR-7.16 | A Table Settings panel lets the user choose columns and set filters in one place. Columns can be reordered by dragging, and one or more leading columns can be frozen. Applied filters show above the table. The old "add a column from the last column" is removed. | Must | Change | All | AUT-9767 (on hold) |
| FR-7.17 | One search box finds text and numbers anywhere in the table, such as a supplier GSTIN, a supplier name or a document number. It highlights matches and says how many it found. Column search narrows a single column. | Must | Change | All | AUT-9767; epic scope "universal search" |
| FR-7.18 | Every document has a distinct ID, shown in the table and in reports. The user can paste a list of IDs to find exactly those documents, and then take bulk actions on them. *To confirm which recon comes first* | Must | New | All | AUT-10345, AUT-9708 |

### 8.8 IMS vs PR linking restriction

In short: on the first IMS vs PR run, old purchase invoices already matched, accepted or rejected in 2B vs PR are tagged, marked Removed and kept out of linking. They can't pair with the wrong IMS document, so the same invoice doesn't show one way in IMS vs PR and another in 2B vs PR. This is how linking IMS invoices to invoices already matched in 2B is handled. Ticket: AUT-9499. Cross-year matching is task 13.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-8.1 | On the first IMS vs PR run for a GSTIN, before matching, each purchase invoice whose return period is three or more months before the run month is looked up in 2B vs PR. The lookup matches on financial year, buyer GSTIN, supplier GSTIN, document number and type. | Must | New | IMS | Both recons key purchase rows on year, GSTINs, number and type |
| FR-8.2 | If the invoice is matched there (exact, rule, linked or grouped), it's tagged "Matched in 2B". If it was accepted there, it's tagged "Accepted in 2B"; if rejected, including purchase-only rejects, "Rejected in 2B". | Must | New | IMS | — |
| FR-8.3 | A tagged invoice gets IMS Document Status "Removed", and is kept out of exact, probable and mismatch matching and the Link picker. | Must | New | IMS | Saved as completed, so runs skip it |
| FR-8.4 | Invoices from the last three months, and invoices without a qualifying 2B result, go through normal matching. | Must | New | IMS | — |
| FR-8.5 | Later runs don't repeat the lookup, and tags stay. | Must | New | IMS | — |
| FR-8.6 | Tagged invoices aren't counted in the four buckets or included in bucket reports (the Excluded rule). | Must | New | IMS | — |
| FR-8.7 | GSTR-3B isn't affected: its autofill reads 2B vs PR only. | Must | Keep | IMS | GSTR-3B autofill is built on 2B vs PR |
| FR-8.8 | Tagged invoices sit in the Excluded drawer with their tag and a 2B reference: 2B document number, period and reconciliation. | Must | New | IMS | — |
| FR-8.9 | Unflag, on one row or in bulk, returns an invoice to Missing and to normal matching from the next run. It's never tagged again. | Must | New | IMS | — |
| FR-8.10 | IMS portal actions are blocked on tagged invoices ("Already settled via GSTR-2B"). Bulk actions skip them and say how many were skipped. | Must | New | IMS | No IMS record is left to act on |
| FR-8.11 | A real IMS record for the same invoice wins: the invoice isn't tagged, and matches as usual. *To confirm* | Should | New | IMS | — |
| FR-8.12 | Tagging and Unflag are recorded in the row's history. | Should | New | IMS | — |
| FR-8.13 | Probable, mismatched and missing invoices in 2B vs PR get no tag, and neither do GSTINs with no 2B vs PR reconciliation. *Purchase-only accepts: to confirm* | Must | New | IMS | — |
| FR-8.14 | If no 2B vs PR reconciliation existed at the first IMS run, the lookup runs once when one appears, for old invoices still in Missing. Tagged rows are re-checked if their 2B state changes later. *To confirm* | Should | New | IMS | Recommended in AUT-9499 |

### 8.9 Live report status (Centrifugo)

In short: in phase 1, only report status is live, so users see when a report is ready without reloading. Live status of recon execution, bulk jobs, action sync and other users' changes is phase 2 (§7). Backend builds it; screens subscribe. Ticket: AUT-9912.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-9.1 | Report status (Queued, Generating, Ready, Failed or No data) updates by itself when a report starts, finishes, fails or is retried, with a notice when it's ready. | Must | Change | All | AUT-9912; backend publishes through Centrifugo (`publish_to_channel`, utils/centrifugo.py). Only IMS and return uploads use it today |
| FR-9.2 | A user receives report updates only for reconciliations they can open. The server checks GSTIN access before subscribing. | Must | New | All | — |
| FR-9.3 | Messages carry only IDs, states and counts. Screens fetch the details through the normal API. | Must | New | All | — |
| FR-9.4 | If the connection drops, the Reports drawer says "Live updates paused" and offers Refresh. On reconnecting, it loads the current state instead of replaying missed messages. | Must | New | All | — |
| FR-9.5 | The Refresh button keeps working as a fallback. | Must | Keep | All | — |

### 8.10 Landing page and result flow

In short: one page per recon type, with Configuration to find and manage reconciliations and View Results to see them. Summary, Ledger and Documents open straight away, with the same filters. Tickets: AUT-8307, AUT-9773, AUT-10486, AUT-8717.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-10.1 | The recon page for each recon type has two tabs: Configuration (the list of reconciliations and their set-up) and View Results (Summary, Ledger and Documents). Summary, Ledger and Documents no longer sit on top as separate tabs. | Must | Change | All | Tabs today: Configuration, Summary View, Ledger View, Document View (`ReconcileView`) |
| FR-10.2 | View Results opens the reconciliation the user last viewed or ran, or, if there's none, the organisation's most recent one. A row's View result opens that reconciliation's results. | Must | New | All | AUT-9773 |
| FR-10.3 | The list shows, per row: name and recon type, business units (first GSTIN plus "+ more"), purchase register period, GSTR-2B/2A/IMS period, last run, next run, status, and created by and date. It can be filtered by business units, financial year and status, and searched by name and GSTIN. | Must | Change | All | Only business unit and year filters today |
| FR-10.4 | Each row has View result as its main button, Run now (or Re-run), and a menu with View set-up, Edit, Bulk action, Reconciliation log, History and Delete. Each checks its own permission. | Must | Change | All | Run now checks a permission key that doesn't exist today (RecoJobs Column) |
| FR-10.5 | What a row allows depends on its state, as the table below this one shows. | Must | Change | All | A failed run blocks Run now today |
| FR-10.6 | View result opens Summary straight away for that run, with its GSTINs, periods and all document types applied; there's no Submit. It never loads a different run: if the run is gone, the user sees "This reconciliation isn't available", with a way back. | Must | Change | All | Summary needs Submit today; Documents falls back to the first run |
| FR-10.7 | During a re-run, or after a failed run, results show the last completed run with a banner saying when it finished, or naming the failure with a link to the log. Actions stay off during the run; after it ends, Refresh shows the new result. | Must | New | All | — |
| FR-10.8 | A sticky header shows the way back to all reconciliations, the name and recon type, business units, both periods, and the last completed run's time and status. It has Re-run, Reports and Reconciliation log, each checking its permission. Review & prepare Table 4 comes in phase 2. | Must | New | All | — |
| FR-10.9 | Summary is one comparative table for the run. It has a row per bucket and sub-type (Matched: Exact, Rule, Accepted, Forced; Mismatch: Tax, Invoice no., Date, Probable; Missing on each side; and Total). The two sides sit next to each other, for example GSTR-2B and purchase register, or GSTR-1 and sales register. Each side shows the number of documents and the tax amount, followed by the tax difference between them (with a sign as well as colour), the share of total tax, and View. *Layout to confirm* | Must | Change | All | Amounts only today. AUT-9773 describes two side-by-side cards; see §14 |
| FR-10.10 | Each side counts and totals only its own documents. A pair counts one document on each side. A document found only on the GSTR side counts on that side only, and one found only in the books counts on the books side only. A parent row is the sum of its children on each side, and each side's total is the sum of its rows. "Distinct documents reconciled" is a separate figure. | Must | Change | All | AUT-10486: PR-side counts leak into the GSTR column today |
| FR-10.11 | Summary covers only this run's rows and leaves Excluded rows out, with an Excluded link that opens the drawer. Its download has exactly the screen's numbers. Total tax is IGST + CGST + SGST + cess everywhere. | Must | Change | All | — |
| FR-10.12 | View on a Summary row opens Documents on that bucket and sub-type, with the same filters and the same count. | Must | New | All | — |
| FR-10.13 | One filter bar serves Summary, Ledger and Documents: business units (within the run), document type, period (within the run's range) and Pending for this month. The filters stay when the user moves between views. | Must | Change | All | Each view has its own filter form today |
| FR-10.14 | Ledger shows one row per supplier (per customer in sales recons) in the run: GSTIN and name, number of documents (GSTR and PR), tax difference, and Matched, Mismatch and Missing counts. It covers every GSTIN in the run without a Submit, opens a supplier's documents in Documents, and its totals equal Summary's for the same filters. Excluded rows are left out. | Must | Change | All | Ledger fills in only the first GSTIN today (LedgerFilter) |
| FR-10.15 | Send email to supplier stays in Ledger. Mails are queued and logged, and unregistered suppliers and suppliers without an email address are skipped with a warning. | Must | Keep | All | — |
| FR-10.16 | While results load, the page shows placeholder rows and counts, never zeros, and Download stays off until the data arrives. The same happens on a page change. | Must | Keep | All | Delivered in AUT-8717 and AUT-9013 |
| FR-10.17 | Every result view has a stable link that carries IDs only (recon type, run, view, bucket and filters). Reload, back and forward keep the user's place, and old Summary, Document and Ledger links redirect to the new page for that run. | Must | New | All | — |
| FR-10.18 | Each view and action checks its own permission, on screen and on the server. A reconciliation that covers GSTINs the user can't access shows only their GSTINs, with a note that some are hidden. | Must | Change | All | — |
| FR-10.19 | The list has clear empty states. With no reconciliations yet, it shows a short message with New reconciliation, hidden without permission. When filters match nothing, it shows "No reconciliations match these filters", with Clear filters. | Must | New | All | An empty table today |
| FR-10.20 | A recon-type switcher in the header moves between 2B, 2A and IMS vs PR, showing only the types the user may open. *To confirm* | Should | Change | All | — |
| FR-10.21 | Users can give a reconciliation a display name; the system name stays as the ID. The list sorts by last run, newest first, and any date column can be sorted. *To confirm* | Should | Change | All | Names are "Auto_date_id" today |
| FR-10.22 | A run switcher in the header opens the same view for another run. *To confirm* | Should | New | All | — |
| FR-10.23 | Summary shows the ITC Action split (Accept, Reject and Pending, plus No action in IMS vs PR) by count and tax, and per-GSTIN or per-period breakdowns on demand. *To confirm* | Should | New | All | — |
| FR-10.24 | An intro banner on the recon type page explains the new flow before the user starts. It can be dismissed, and stays dismissed for that user. | Must | New | All | Scope matrix row 1; design pending |

**What each state allows**

| State | Status shows | View result | Run now | Edit | Delete |
|---|---|---|---|---|---|
| Not run yet | "Not run yet" | Off, with "Run this reconciliation to see results" | On | On | On |
| Scheduled | "Scheduled", with the next run time | The last completed result, or off if there's none | On | On | On |
| Queued | "Queued", with how long it has waited | The last completed result, or off | Off | Off | Off |
| Running | "Running", with the step in plain words | The last completed result with a banner, or off before the first run finishes | Off | Off | Off |
| Completed | "Completed", with the finish time | On | On, as Re-run | On | On |
| Completed with a warning | "Completed", with the warning (for example "one side had no data") | On, with the warning on Summary | On | On | On |
| Failed | "Failed", with the reason and a log link | The last completed result with a banner, or off | On, as Retry | On | On |

### 8.11 Set-up page

In short: set up, edit, schedule, run and delete reconciliations, with mistakes caught before saving and clear run states. Ticket: AUT-8637.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-11.1 | The set-up keeps today's fields: business units, financial year, both periods (for example purchase register and GSTR-2B), auto-accept rules, tax amount and taxable value tolerances (₹), frequency, start date and time, auto-refresh, segregate GSTINs, file-location import and export, report type, and supplier filing options. Matching criteria also hold the debit-note card (§8.2) and Turn off Probable Match (§8.12). | Must | Keep | All | `createJob` (reconcile/v2/views.py) |
| FR-11.2 | Every label follows the Nomenclature Dictionary, with the statutory term in the label and the plain meaning on hover. No label says "FTP", "API" or "buffer". | Must | Change | All | Mixed wording today, for example "Buffer Tax Value" |
| FR-11.3 | Everything is checked before saving: required fields, tolerances of zero or more, the period limit (shown in the picker), start not after end, a schedule not in the past, and an auto-refresh day from the 14th to the 28th or "last day of month". The server checks too. | Must | Change | All | The limit is checked only on save today, and a reversed range can hang the server |
| FR-11.4 | A clash means the same recon type, a shared GSTIN and an overlapping GSTR or PR period. It's checked on create and on edit, and different recon types never clash. | Must | Keep | All | — |
| FR-11.5 | A clash message names the GSTIN, the side (GSTR or PR) and the months, and offers three ways on: open the other reconciliation, extend it, or change this one. In a multi-GSTIN set-up, the user can drop just the clashing GSTIN. | Must | Change | All | A generic error today |
| FR-11.6 | With "segregate GSTINs", either every reconciliation is created or none is, and the user sees what was created. | Must | Change | All | No rollback if one fails today |
| FR-11.7 | The recon type can't change after create. | Must | Change | All | An API edit can change it today |
| FR-11.8 | Edit works whenever no run is queued or running; otherwise the user sees "Edit after this run". If a colleague saved first, the save is refused with "Changed by [user] at [time]", and starting a run never overwrites an edit. | Must | Change | All | The last save wins today |
| FR-11.9 | One scheduler covers every reconciliation. Frequency stays once, daily, weekly or monthly (monthly keeps the same date), runs start at the set time, a skipped slot is logged with its reason, and the schedule moves on to the next slot. The list shows the last and next run. | Must | Change | All | The scheduler skips some set-ups and starts a few minutes early today |
| FR-11.10 | Run now is allowed from Not run yet, Completed, Completed with a warning and Failed, and blocked while Queued or Running. One click starts one run; a second press sees "Already running, started by [user]". The row shows Queued only after the server confirms. | Must | Change | All | `executeNow`; two presses can start two runs today |
| FR-11.11 | A run waits for the ERP import to finish, and stops with a clear message if the import fails. With GSTR-2B auto-refresh on, it pulls the latest GSTR-2B first, and if that pull fails, it doesn't quietly use old data. | Must | Change | All | — |
| FR-11.12 | A run's life is Not run yet, then (Scheduled), Queued and Running, ending as Completed, Completed with a warning, or Failed. Running shows the step in plain words. Completed shows only once results are rebuilt and synced actions applied. Each step has a time limit; going past it fails the run, with the reason. | Must | Change | All | No failure hooks or timeouts in the run flow today |
| FR-11.13 | During a run, actions and bulk jobs are refused with a clear reason. Users never see empty or half-built results: new results are built beside the old ones and switched in when complete. | Must | Change | All | Actions aren't checked against runs today |
| FR-11.14 | Delete asks for confirmation, then an OTP that the server also checks. It's blocked while a run is queued or running or a report is generating. The confirm step lists what will be lost: actions taken, reports, reconciliations that sync from this one, and GSTR-3B use. Delete runs as a tracked job, with retry. | Must | Change | All | `deleteJob` |
| FR-11.15 | Set-up, edit, run, delete, bulk jobs, the log and reports each have their own permission, checked on screen and on the server. IMS vs PR gets its own permission set. | Must | Change | All | One permission key covers several of these today, and IMS vs PR has no entry |
| FR-11.16 | The set-up also shows date-wise matching, action sync and the supplier filing rules. Other API-only settings stay admin-only, and each reconciliation has a settings summary. *To confirm* | Should | Change | All | — |
| FR-11.17 | When tolerances or auto-accept rules change after a run, the user is warned that the change applies to open rows only, and is offered a one-off re-check of auto-matched rows that keeps manual actions. *To confirm* | Should | New | All | Matched rows are never re-checked today |
| FR-11.18 | A pre-run check shows, for each GSTIN and month, when GSTR data was last fetched, how many purchase register rows there are, and the ERP import status. If one side is empty it warns; if both are empty it blocks. *To confirm* | Should | New | All | — |
| FR-11.19 | Admins can cancel a queued or running run, or reset a stuck one, and each cancel or reset is logged. When one GSTIN fails, the others finish, the run ends "Completed with a warning", and Retry reruns only the failed GSTINs. *To confirm* | Should | New | All | — |
| FR-11.20 | Delete is soft at first, so a reconciliation can be restored for a while. If a filed GSTR-3B relies on it, only admins can delete it, with a reason. *To confirm* | Should | Change | All | — |
| FR-11.21 | GSTR-2B fetches retry on failure, show their status and time, alert when the portal login expires, and don't treat an empty fetch as final. Purchase register uploads give a row-level error report, template help and a size limit. | Should | Change | All | — |
| FR-11.22 | In IMS vs PR, IMS data is fetched from GSTN during set-up, with clear progress, success and error states. If the fetch fails, the exact error shows. If the GST portal session has expired, the OTP screen opens and the fetch can be retried. | Must | New | IMS | Scope matrix row 8 |

### 8.12 Turn off Probable Match

In short: a set-up option to skip probable matching, so only exact matches are made and the rest waits in Missing for the user. Ticket: AUT-10663.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-12.1 | Matching criteria on the set-up has a "Turn off Probable Match" checkbox for every recon type: 2B vs PR, 2A vs PR, IMS vs PR, 6A, 8A, GSTR-1 vs sales, e-invoice and e-way bill. It's unticked by default, so nothing changes for existing users. Help text: "Only exact matches will be made. Invoices that don't match exactly will stay in Missing buckets for you to link manually." | Must | New | Every recon type | — |
| FR-12.2 | The checkbox can be changed from Edit set-up, and the change applies from the next run. | Must | New | Every recon type | — |
| FR-12.3 | When ticked, the Probable Match step is skipped. Sync, exact match, accept rules, tolerances and the 180-day ITC reversal run as today. Invoices that don't match exactly stay unpaired in Missing, the same end state as after a Delink. | Must | New | Every recon type | Probable pass in reco_probable_match.py and reco_probable_match_general.py |
| FR-12.4 | Untouched Probable pairs from earlier runs split back to Missing on the next run. Probable pairs already accepted, rejected or linked aren't touched. | Must | New | Every recon type | — |
| FR-12.5 | The result shows a "Probable Match: Off" tag, and the Probable count shows 0, with a tooltip explaining why. | Must | New | Every recon type | — |
| FR-12.6 | GSTR-3B autofill: with Probable off, those invoices sit in Missing and could be counted if the user's autofill includes that bucket. *To confirm with the tax team* | Should | New | 2B | — |
| FR-12.7 | The setting is recorded in the reconciliation's history (§8.4) and shown in its settings summary. | Should | New | Every recon type | — |

### 8.13 Same invoice across financial years

In short: when an invoice matches on everything except the year of its date, the pair shows in Mismatch for the user to decide, instead of both sides sitting in Missing. Ticket: AUT-10362.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-13.1 | When the invoice number (after clean-up), supplier GSTIN, buyer GSTIN and all values (taxable value and tax, within tolerance) match, and only the date falls in a different financial year, the pair lands in Mismatch as a Date mismatch labelled "Different financial year". *To confirm with the tax reviewer* | Must | Change | 2B, 2A, IMS | Since AUT-7548, exact-match keys include the document-date year (`idt_f_year_reco`): process_reco_2b.py:107-112 (2B), process_reco_v2.py:101-106 (2A), process_reco_general.py:225-227 (IMS). So today both sides stay in Missing. 6A, 8A and sales recons don't check the year |
| FR-13.2 | Such pairs are never matched or accepted automatically; auto-accept rules, the invoice-date rule included, don't clear them. The user decides: Accept moves the pair to Matched as Accepted, and Delink sends both to Missing. | Must | New | 2B, 2A, IMS | The invoice-date accept rule already needs the same year (AUT-6894) |
| FR-13.3 | If any value differs, the documents stay apart in Missing, as today, because invoice numbers often restart each financial year. | Must | Keep | 2B, 2A, IMS | — |
| FR-13.4 | The row shows both dates, and the financial year each belongs to. | Must | New | 2B, 2A, IMS | — |
| FR-13.5 | Manual links across financial years stay allowed; the user decides. *To confirm* | Must | Keep | All | No year check on Link today (`autoGetInvoiceData`, reconcile/v2/views.py:2071) |
| FR-13.6 | Invoices tagged as settled in 2B (§8.8) are never paired this way. | Should | New | IMS | — |
| FR-13.7 | A Mismatch filter finds "Different financial year" pairs. | Should | New | 2B, 2A, IMS | — |

### 8.14 IMS vs PR actions

In short: in IMS vs PR, users set a credit note's ITC reduction and remarks where they take the IMS action, upload from the floating bar, and follow uploads that span pages. Ticket: AUT-9927.

| ID | Requirement | Priority | vs today | Applies to | Dev note |
|---|---|---|---|---|---|
| FR-14.1 | For credit and debit note rows where the portal allows it, the IMS action controls include ITC Reduction (Yes/No) and Remarks, plus the declared IGST, CGST, SGST and cess as in the IMS module. Other rows don't show these fields. *To confirm the declared amounts: AUT-9927 names Yes/No and Remarks* | Must | New | IMS | AUT-9927; reuse the IMS module's rules |
| FR-14.2 | The reduction and remarks are saved in the same step as the IMS action (Accept, Reject or Pending), with no separate save, and existing values are prefilled. | Must | New | IMS | Same submit call as the IMS action |
| FR-14.3 | Checks match the IMS module exactly. For example, CGST must equal SGST, the declared amount can't be more than the invoice's tax, and remarks follow the same rules. A value that fails isn't saved, and the exact message shows. | Must | New | IMS | The same server-side rules as the IMS module |
| FR-14.4 | The existing IMS bulk CSV can be uploaded from IMS vs PR, with the same template, checks and results as in the IMS module. | Must | New | IMS | The same bulk endpoint and format; no new format |
| FR-14.5 | Values set in IMS vs PR and in the IMS module are one record: a change in one shows in the other. | Must | New | IMS | One source of truth |
| FR-14.6 | The floating action bar in IMS vs PR has the Upload toggle, working as it does on the other recon screens. *To confirm with design* | Must | Change | IMS | Scope matrix row 31 |
| FR-14.7 | When the user uploads a selection that spans pages, its status shows live (In progress, Completed or Failed) for the whole selection. Failed invoices are listed with the reason. On a timeout, a clear message shows, and the status can be checked again. | Must | New | IMS | Scope matrix row 32; polling (live upload status is phase 2) |

## 9. User acceptance criteria

Every Must requirement has at least one happy path and at least one unhappy path: an error, an empty state, an edge case or a permission check. Messages in quotes are the exact wording to show. Examples use made-up data.

### 9.1 Bucket optimisation: APIs and reports

**AC-1.1 · Open Documents after a run** · FR-1.1, FR-1.3 · Happy path
- **Given** a 2B vs PR reconciliation has finished a run
- **When** the user opens Documents
- **Then** All, Matched, Mismatch and Missing show with their counts, the Excluded drawer shows beside them, and every row shows its Match Type, ITC Action and ITC Status.

**AC-1.2 · A bucket with nothing in it** · FR-1.1, FR-1.16 · Empty state
- **Given** the run found no mismatches
- **When** the user opens Mismatch
- **Then** the bucket says "No mismatches in this run". With filters on and nothing matching, it says "No rows match these filters" and offers Clear filters.

**AC-1.3 · A different buyer GSTIN never pairs** · FR-1.1 · Edge case
- **Given** a purchase invoice and a GSTR-2B invoice with the same number and supplier, but different buyer GSTINs
- **When** the run finishes
- **Then** they don't pair; each sits in Missing on its own side.

**AC-1.4 · One rule for every screen** · FR-1.2, FR-1.15 · Happy path
- **Given** an invoice sits in Mismatch
- **When** the user compares the Mismatch tab, the Summary count and the Mismatch report
- **Then** all three show the invoice under Mismatch, and the counts agree.

**AC-1.5 · The latest run fails partway** · FR-1.2 · Unhappy path
- **Given** the latest run failed partway through
- **When** the user opens Documents
- **Then** the last completed result shows, a note says the latest run failed, and no partial results appear.

**AC-1.6 · Partly blocked credit** · FR-1.3 · Edge case
- **Given** an invoice where some line items are blocked credit
- **When** the user views its row, and then accepts it
- **Then** ITC Status reads "Partial Eligible" both before and after the Accept.

**AC-1.7 · Actions on a Missing row** · FR-1.4 · Happy path
- **Given** a row in Missing that isn't grouped
- **When** the user opens its actions
- **Then** Accept, Reject, Mark Pending, Group and Find Match / Link are offered, Delink isn't, and Ungroup appears only on grouped rows.

**AC-1.8 · A row the system excluded** · FR-1.4, FR-1.14 · Edge case
- **Given** a row the system moved to Excluded because an amendment replaced it
- **When** the user opens it in the Excluded drawer
- **Then** no actions are offered, and the row isn't counted in any bucket or in Summary.

**AC-1.9 · Accept a mismatched invoice** · FR-1.5, FR-1.15 · Happy path
- **Given** an invoice in Mismatch with ITC Action "Pending"
- **When** the user clicks Accept
- **Then** the row moves to Matched with Match Type "Accepted" and ITC Action "Accept". Mismatch shows one fewer and Matched one more, without a reload, and the row's history records the change.

**AC-1.10 · Someone else changed the row first** · FR-1.5 · Unhappy path
- **Given** two users have the same Mismatch row open
- **When** user A accepts it, and then user B clicks Accept
- **Then** user B sees "This row was changed by [user] at [time]. Reload to see the latest.", and nothing else changes.

**AC-1.11 · Reject a Missing row** · FR-1.6, FR-1.14 · Happy path
- **Given** a purchase invoice in Missing
- **When** the user clicks Reject
- **Then** it moves to the Excluded drawer with the reason "User rejected", and it's no longer in any bucket count or report.

**AC-1.12 · Reject isn't offered on a Matched row** · FR-1.4, FR-1.6 · Unhappy path
- **Given** a row in Matched
- **When** the user opens its actions
- **Then** Reject isn't offered. Once the user delinks the pair, Reject is offered on each half in Missing.

**AC-1.13 · Hold a decision** · FR-1.7 · Happy path
- **Given** a row in Matched with ITC Action "Accept"
- **When** the user clicks Mark Pending
- **Then** the row stays in Matched, ITC Action reads "Pending", and Accept is offered again.

**AC-1.14 · Pending doesn't stop the 180-day reversal** · FR-1.7 · Edge case
- **Given** a 2B vs PR row with ITC Action "Pending" that stays unpaid past 180 days
- **When** the 180-day reversal runs
- **Then** the row is flagged "> 180 Days" and reversed as usual. Pending doesn't stop it.

**AC-1.15 · Delink a wrong pair** · FR-1.8 · Happy path
- **Given** a pair in Mismatch
- **When** the user clicks Delink
- **Then** both invoices move to Missing, each on its own side, with ITC Action "Pending".

**AC-1.16 · Delink a row accepted on its own** · FR-1.8 · Edge case
- **Given** a purchase invoice that was accepted on its own from Missing, with no partner
- **When** the user clicks Delink
- **Then** only that invoice goes back to Missing; nothing is created or removed on the GSTR side.

**AC-1.17 · Link two missing invoices** · FR-1.9 · Happy path
- **Given** a purchase invoice in "Missing in 2B" and a GSTR-2B invoice in "Missing in PR"
- **When** the user opens Find Match on one, picks the other, and clicks Link
- **Then** both move to Matched as one row with Match Type "Forced match".

**AC-1.18 · Link a row that's already linked** · FR-1.9 · Unhappy path
- **Given** the user's page is out of date, and a colleague has already linked one of the two rows
- **When** the user clicks Link
- **Then** the link is refused with "This document has changed. Refresh to see the latest.", and nothing is linked twice.

**AC-1.19 · Step back twice** · FR-1.10 · Happy path
- **Given** the user accepted a Mismatch row and then marked it Pending
- **When** the user clicks Revert, and then clicks Revert again
- **Then** the first click gives Matched with ITC Action "Accept", and the second gives Mismatch with its original mismatch type.

**AC-1.20 · No Revert after a re-run** · FR-1.10, FR-1.11 · Unhappy path
- **Given** the user rejected a row, and the reconciliation has re-run since
- **When** the user opens the row in Excluded
- **Then** Revert isn't offered, and Delink is offered to send the row back to Missing.

**AC-1.21 · A re-run keeps Matched rows** · FR-1.11 · Happy path
- **Given** a Matched row with ITC Action "Pending", and a rejected row in Excluded
- **When** the reconciliation re-runs
- **Then** the Matched row keeps its Match Type and "Pending" and still offers Accept, and the rejected row stays in Excluded.

**AC-1.22 · Bulk accept** · FR-1.12 · Happy path
- **Given** the user selects several rows in Mismatch
- **When** they click Accept
- **Then** every selected row moves to Matched as Accepted, and a message says how many changed.

**AC-1.23 · Some selected rows can't take the action** · FR-1.12 · Unhappy path
- **Given** the selection includes rows already accepted in Matched
- **When** the user clicks Accept
- **Then** only the rows that can take it change, and the others are listed with the reason "Already accepted".

**AC-1.24 · An IMS action reaches the portal** · FR-1.13 · Happy path
- **Given** an IMS vs PR row in Mismatch, for a period whose GSTR-3B isn't filed
- **When** the user clicks Accept
- **Then** the row moves to Matched as Accepted, the same action is sent to IMS on the GST portal, and the IMS module shows it too.

**AC-1.25 · The portal doesn't answer** · FR-1.13 · Unhappy path
- **Given** the GST portal is slow or down
- **When** the user accepts an IMS vs PR row
- **Then** the row doesn't move, a message says the portal didn't respond, and Retry is offered. The reconciliation and the portal never disagree without a visible error.

**AC-1.26 · GSTR-3B already filed** · FR-1.13 · Unhappy path
- **Given** the period's GSTR-3B is filed
- **When** the user opens an IMS vs PR row from that period
- **Then** Accept, Reject, Mark Pending and Revert are locked, and the reason is shown.

**AC-1.27 · Excluded rows stay out of reports** · FR-1.14, FR-1.17 · Happy path
- **Given** the Excluded drawer has rows in it
- **When** the user downloads the All report
- **Then** none of the Excluded rows are in the file.

**AC-1.28 · 2A counts groups and links** · FR-1.15 · Edge case
- **Given** a 2A vs PR reconciliation with a group in Missing and a linked set in Matched
- **When** the user opens Summary
- **Then** the group is counted under Missing, and the linked set under Matched.

**AC-1.29 · Combine filters** · FR-1.16 · Happy path
- **Given** the user is on Matched
- **When** they filter Match Type "Forced match" and ITC Action "Pending"
- **Then** only forced matches that are still pending show, with a chip for each filter and the number of rows found.

**AC-1.30 · Download a bucket** · FR-1.17 · Happy path
- **Given** the user is on Matched, with B2B invoices and credit notes selected
- **When** they click Download
- **Then** they get one file with one sheet holding both types, with the screen's columns and titles and the filters they applied.

**AC-1.31 · Notes and bills of entry in one report** · FR-1.17 · Edge case
- **Given** the bucket has invoices, credit notes and bills of entry
- **When** the user downloads it
- **Then** every document's number and date sit in the shared "Invoice / Note / BOE No." and date columns.

**AC-1.32 · A report with nothing in it** · FR-1.17 · Empty state
- **Given** the chosen filters leave nothing to include
- **When** the report is generated
- **Then** its status reads "No data", instead of staying "Processing".

**AC-1.33 · See where an accepted row came from** · FR-1.22 · Happy path
- **Given** the user accepted a row from Mismatch whose sub-type was Tax mismatch
- **When** they open Matched
- **Then** the row's "Accepted from" reads "Mismatch · Tax mismatch", the column's filter can pick that value, and the Matched report shows the same value.

**AC-1.34 · A row accepted before this release** · FR-1.22 · Edge case
- **Given** a row that was accepted before this release
- **When** the user views it in Matched
- **Then** "Accepted from" reads "Not recorded", and the filter can pick that value.

**AC-1.35 · Select all invoice types** · FR-1.23 · Happy path
- **Given** the user opens the bucket download for Mismatch
- **When** they click Select all and download
- **Then** every invoice type present in Mismatch is selected, and the report includes them all.

**AC-1.36 · Only types that exist** · FR-1.23 · Edge case
- **Given** a bucket with no import rows
- **When** the user opens the invoice-type picker
- **Then** the import types aren't listed.

**AC-1.37 · A 2A report with grouped records** · FR-1.24 · Happy path
- **Given** a 2A vs PR reconciliation with a group in Missing
- **When** the user downloads the Missing report
- **Then** the group's documents appear with their Grouping tag and group reference, as in 2B.

**AC-1.38 · A 2A report with no groups** · FR-1.24 · Edge case
- **Given** a 2A vs PR reconciliation with no groups
- **When** the user downloads the Missing report
- **Then** the Grouping column is present and empty, and the report works as usual.

**AC-1.39 · Generate a report from the drawer** · FR-1.25 · Happy path
- **Given** the user clicks Reports and picks "Bucket wise"
- **When** they click Generate
- **Then** the drawer switches to Generated Reports and shows the new report's card with its progress, and a bell notice offers Download when it's ready.

**AC-1.40 · Leave while a report builds** · FR-1.25 · Edge case
- **Given** a report is generating
- **When** the user leaves the page and comes back to Reports
- **Then** the job has carried on, the card shows its latest state, and the filters they chose are still set on Generate Report.

**AC-1.41 · Retry a failed report** · FR-1.26 · Happy path
- **Given** a report card that shows Failed
- **When** the user clicks Retry and the report completes
- **Then** the same card moves to Processing and then Completed, and no second card appears.

**AC-1.42 · The retry fails again** · FR-1.26 · Unhappy path
- **Given** a retried report fails again
- **When** the user looks at its card
- **Then** it shows Failed with the latest reason, and the retry history lists both attempts.

**AC-1.43 · Select every matching row** · FR-1.27, FR-1.28 · Happy path
- **Given** Mismatch has 480 rows across 10 pages
- **When** the user clicks Select all
- **Then** all 480 rows are selected, and the bulk bar, in its usual place, says "480 selected" and offers the actions that fit.

**AC-1.44 · A filter changes after selecting** · FR-1.27 · Unhappy path
- **Given** the user has selected every row across pages
- **When** they change a filter
- **Then** the selection is cleared, and a message says "Selection cleared because the filters changed."

**AC-1.45 · A mixed selection on the bulk bar** · FR-1.28 · Edge case
- **Given** the user selects Mismatch and Missing rows in All
- **When** the bulk bar shows
- **Then** it offers only the actions that fit at least one selected row, and applies each to the rows that can take it (FR-1.12).

**AC-1.46 · Buttons in a sales recon** · FR-1.29 · Happy path
- **Given** a GSTR-1 vs Sales reconciliation with a row in Mismatch
- **When** the user opens the row's actions
- **Then** the buttons have the same labels as on today's sales screens, plus Revert, and there are no ITC Status or ITC Action columns.

**AC-1.47 · Only today's sales buttons** · FR-1.29 · Edge case
- **Given** a sales recon
- **When** the user opens any row's actions, in any bucket
- **Then** only today's sales buttons for that row appear, plus Revert, and no purchase-only action is added.

**AC-1.48 · An action lands where it always did** · FR-1.30 · Happy path
- **Given** a row in Mismatch
- **When** the user clicks Accept
- **Then** the row goes to Accepted records, as today, and because Accepted records is now part of Matched, it shows in Matched as Accepted.

**AC-1.49 · Every button follows the bucket table** · FR-1.30 · Edge case
- **Given** any recon type, and any action that exists today
- **When** the user takes that action
- **Then** the row lands in the new bucket that holds the bucket the action sent it to before, as the table in §8.1 shows.

### 9.2 B2B ↔ debit note linking

**AC-2.1 · Turn it on** · FR-2.2, FR-2.3 · Happy path
- **Given** a 2B vs PR reconciliation
- **When** the user opens set-up, turns on "Match purchase invoices with supplier debit notes" and saves
- **Then** Supplier GSTIN, Buyer GSTIN and Reverse charge show ticked and locked. Invoice date, tax amount and taxable value are ticked, with ₹0 buffers. A note says the setting applies from the next run.

**AC-2.2 · The IMS vs PR card** · FR-2.3 · Edge case
- **Given** an IMS vs PR reconciliation
- **When** the user opens the debit-note card
- **Then** there's no Reverse charge row, and every other row is the same as on 2B vs PR.

**AC-2.3 · An invoice matched to a debit note** · FR-2.1, FR-2.4, FR-2.7 · Happy path
- **Given** the setting is on with the default ticks. A purchase invoice has no B2B match, and the supplier filed a debit note with the same supplier and buyer GSTIN, date, tax and taxable value.
- **When** the reconciliation runs
- **Then** the pair lands in Matched as "Exact match" with a "Debit note" tag.

**AC-2.4 · The setting is off** · FR-2.1, FR-2.2 · Unhappy path
- **Given** the setting is off, and the same invoice and debit note exist
- **When** the reconciliation runs
- **Then** no debit notes are tried, and both stay in Missing, as today.

**AC-2.5 · Only a credit note fits** · FR-2.4 · Unhappy path
- **Given** the only supplier document with the same values is a credit note
- **When** the reconciliation runs
- **Then** the purchase invoice isn't matched to it, and both stay where normal matching puts them.

**AC-2.6 · A B2B match comes first** · FR-2.5 · Happy path
- **Given** a purchase invoice has an exact B2B match, and a debit note that also fits
- **When** the reconciliation runs
- **Then** the invoice matches the B2B invoice, and the debit note is left for other invoices.

**AC-2.7 · A debit note beats a looser invoice match** · FR-2.5 · Edge case
- **Given** a purchase invoice has no exact B2B match, but a looser invoice-number match exists with a different B2B invoice, and a debit note fits exactly
- **When** the reconciliation runs
- **Then** the invoice matches the debit note, because the debit-note pass runs before the looser passes.

**AC-2.8 · The same number breaks a tie** · FR-2.6 · Happy path
- **Given** two debit notes fit one purchase invoice, and one of them has the invoice's number
- **When** the reconciliation runs
- **Then** the invoice matches the note with the same number.

**AC-2.9 · Two notes, neither with the same number** · FR-2.6 · Unhappy path
- **Given** two debit notes fit one purchase invoice equally, and neither has its number
- **When** the reconciliation runs
- **Then** nothing is matched, and all three stay in Missing.

**AC-2.10 · The buffer isn't the reconciliation's tolerance** · FR-2.7, FR-2.12 · Edge case
- **Given** a taxable value differs by ₹5, the card's buffer is ₹0, and the reconciliation's own tolerance is ₹10
- **When** the reconciliation runs
- **Then** the pair doesn't match; neither the reconciliation's tolerance nor its auto-accept rules apply.

**AC-2.11 · Numbers differ, number row unticked** · FR-2.8 · Happy path
- **Given** the number row is unticked, and the invoice number differs from the note number
- **When** the reconciliation runs
- **Then** the pair matches, the system remark column says "Invoice number differs from note number", and the user's Remarks stay as they were.

**AC-2.12 · Numbers differ, number row ticked** · FR-2.3, FR-2.8 · Unhappy path
- **Given** the number row is ticked, and the numbers differ
- **When** the reconciliation runs
- **Then** the pair doesn't match, and both stay in Missing.

**AC-2.13 · Accept a debit-note pair** · FR-2.9 · Happy path
- **Given** a debit-note pair in Matched with ITC Action "Pending"
- **When** the user clicks Accept
- **Then** ITC Action becomes "Accept" on both halves, with no error.

**AC-2.14 · Delink a debit-note pair** · FR-2.9 · Edge case
- **Given** a debit-note pair in Matched
- **When** the user clicks Delink
- **Then** the purchase invoice goes back to "Missing in 2B" (or IMS), and the debit note to "Missing in PR", each keeping its own document type.

**AC-2.15 · Turn the setting off later** · FR-2.10 · Edge case
- **Given** earlier runs made debit-note matches
- **When** the user turns the setting off and runs again
- **Then** the existing matches stay, and no new debit notes are tried.

**AC-2.16 · Change the ticks after a run** · FR-2.10 · Happy path
- **Given** a run made matches with the old ticks
- **When** the user changes the ticks and runs again
- **Then** the earlier matches stay, and the new ticks apply to rows that are still open.

**AC-2.17 · A card that's too loose** · FR-2.11 · Unhappy path
- **Given** the user unticks every amount row
- **When** they try to save
- **Then** Save is blocked with "Tick at least one amount, and the date or the number."

**AC-2.18 · Link an invoice to a debit note by hand** · FR-2.15 · Happy path
- **Given** a purchase invoice in Missing, and the supplier's debit note in Missing on the other side
- **When** the user opens Find Match on the invoice, picks the debit note and clicks Link
- **Then** both move to Matched as one "Forced match" row, and each half keeps its own document type.

**AC-2.19 · Bulk link invoices and debit notes** · FR-2.15 · Happy path
- **Given** a bulk file that pairs purchase invoices with debit notes
- **When** it's processed
- **Then** each valid pair lands in Matched as "Forced match", and the job's results show when it finishes.

**AC-2.20 · A pair with a credit note** · FR-2.15 · Unhappy path
- **Given** a bulk file row that pairs a purchase invoice with a credit note
- **When** it's processed
- **Then** that row fails with "Only debit notes can be linked to invoices", and the other rows go ahead.

### 9.3 Group force match

**AC-3.1 · Group an invoice with its credit note** · FR-3.1, FR-3.2, FR-3.3 · Happy path
- **Given** GSTR-2B has an invoice (tax ₹180) and a credit note (tax ₹36) from the same supplier in Missing, with the same buyer GSTIN, place of supply, reverse charge and ITC eligibility
- **When** the user selects both and clicks Group
- **Then** one row tagged "Grouped in GSTN data" shows in Missing, with net tax ₹144.

**AC-3.2 · Documents that don't belong together** · FR-3.2 · Unhappy path
- **Given** two documents with different places of supply
- **When** the user tries to group them
- **Then** Group is refused, with "These documents have different places of supply."

**AC-3.3 · Invoices only** · FR-3.1 · Unhappy path
- **Given** the user selects two invoices and no note
- **When** they click Group
- **Then** Group is refused, with "A group needs at least one invoice and one note."

**AC-3.4 · Group in 2A** · FR-3.1, FR-3.2 · Happy path
- **Given** a 2A vs PR reconciliation with a purchase invoice and its credit note in Missing
- **When** the user groups them
- **Then** the group shows in Missing, as in 2B, with ITC eligibility checked on the purchase side only.

**AC-3.5 · A debit note in the group** · FR-3.3 · Edge case
- **Given** an invoice with tax ₹180 and a debit note with tax ₹18
- **When** the user groups them
- **Then** the group's net tax is ₹198, in totals and in line items.

**AC-3.6 · A document someone just grouped** · FR-3.4 · Unhappy path
- **Given** a colleague grouped one of the documents the user has selected
- **When** the user clicks Group
- **Then** it's refused with "This document has changed", and the list refreshes.

**AC-3.7 · Groups survive a re-run** · FR-3.4 · Happy path
- **Given** a group in Missing
- **When** the reconciliation re-runs
- **Then** the group is still there, unchanged.

**AC-3.8 · A note from a later month** · FR-3.5 · Happy path
- **Given** an August invoice and an October credit note from the same supplier
- **When** the user groups them, and links the group in October
- **Then** the group takes October as its period, and the linked set counts in October.

**AC-3.9 · A linked set in a later month** · FR-3.5 · Edge case
- **Given** a group was linked in October with ITC Action "Accept"
- **When** the user turns on Pending for this month in November
- **Then** the set is hidden, because it was matched in October.

**AC-3.10 · Link a group to one invoice** · FR-3.6, FR-3.7, FR-3.8, FR-3.13 · Happy path
- **Given** the group from AC-3.1 (net tax ₹144), and a purchase invoice with tax ₹144 in Missing
- **When** the user opens Find Match on the group, picks the invoice, and clicks Link
- **Then** one "Forced match" row shows in Matched with ₹144 on each side and a list of its three documents, and all three documents moved together.

**AC-3.11 · Link a group to a group** · FR-3.7 · Happy path
- **Given** a purchase-side group and a GSTR-side group from the same supplier
- **When** the user links them
- **Then** one "Forced match" row shows both groups' net totals and all their documents.

**AC-3.12 · Nothing to link on the other side** · FR-3.6 · Empty state
- **Given** the other side has no Missing rows or groups from this supplier
- **When** the user opens Find Match on a group
- **Then** it says "No missing documents from this supplier on the other side", and offers to search other suppliers.

**AC-3.13 · The totals differ** · FR-3.7, FR-3.8 · Edge case
- **Given** a group with net tax ₹144, and an invoice with tax ₹150
- **When** the user links them
- **Then** the link goes ahead with no warning.

**AC-3.14 · A different supplier GSTIN across the link** · FR-3.8 · Edge case
- **Given** a group and an invoice whose supplier GSTINs differ
- **When** the user links them
- **Then** the link goes ahead (and is tagged "Supplier GSTIN Mismatch", to confirm).

**AC-3.15 · Accept a group without linking** · FR-3.9 · Happy path
- **Given** a group in Missing
- **When** the user clicks Accept
- **Then** it moves to Matched as "Accepted", still grouped.

**AC-3.16 · The supplier hasn't filed (2A)** · FR-3.9, FR-3.14 · Unhappy path
- **Given** a 2A vs PR reconciliation set to exclude suppliers who haven't filed, and a group from such a supplier
- **When** the user clicks Accept on the group
- **Then** Accept is blocked, with the supplier-filing reason shown.

**AC-3.17 · Delink a linked set** · FR-3.10 · Happy path
- **Given** the linked set from AC-3.10
- **When** the user clicks Delink
- **Then** the group goes back to Missing still grouped, and the purchase invoice goes back to Missing on its own.

**AC-3.18 · Ungroup a group** · FR-3.11 · Happy path
- **Given** a group in Missing
- **When** the user clicks Ungroup
- **Then** its documents return to Missing as single rows.

**AC-3.19 · Ungroup on a linked set** · FR-3.10, FR-3.11 · Unhappy path
- **Given** a linked set in Matched
- **When** the user opens its actions
- **Then** Ungroup isn't offered. The user delinks first, then ungroups in Missing.

**AC-3.20 · Revert a link** · FR-3.12 · Happy path
- **Given** the user just linked a group to an invoice
- **When** they click Revert
- **Then** both sides go back to Missing as they were: the group still grouped, the invoice single.

**AC-3.21 · No Revert for Group** · FR-3.12 · Unhappy path
- **Given** the user grouped two documents and then accepted the group
- **When** they click Revert
- **Then** the Accept is undone, and Revert disappears, because Group can't be reverted.

**AC-3.22 · A save fails halfway** · FR-3.13 · Unhappy path
- **Given** saving a link fails partway through
- **When** the user looks at the documents
- **Then** nothing is linked, all of them are where they were, and the user sees "Couldn't link these documents. Try again."

**AC-3.23 · Two users link the same documents** · FR-3.13 · Unhappy path
- **Given** two users try to link the same group at the same moment
- **When** both click Link
- **Then** the first link lands, and the second user is told the documents have changed.

**AC-3.24 · Group to group in 2A** · FR-3.14 · Happy path
- **Given** a 2A vs PR reconciliation, with a group on each side
- **When** the user links the two groups
- **Then** the link is allowed, and shows as one "Forced match" row.

**AC-3.25 · One-step group-and-link in 2A** · FR-3.14 · Edge case
- **Given** a 2A vs PR reconciliation
- **When** the user tries the one-step group-and-link with several documents on both sides
- **Then** it's refused, as today, and grouping first and then linking works.

**AC-3.26 · Group in IMS vs PR** · FR-3.1, FR-3.2, FR-3.22 · Happy path
- **Given** an IMS vs PR reconciliation with an invoice and its credit note in Missing on the IMS side, neither tagged as settled in 2B
- **When** the user groups them
- **Then** one row tagged "Grouped in GSTN data" shows in Missing, as in 2B.

**AC-3.27 · Accept a linked set in IMS vs PR** · FR-3.19, FR-3.21 · Happy path
- **Given** an IMS vs PR linked set with two IMS documents and one purchase invoice, all in periods whose GSTR-3B isn't filed
- **When** the user clicks Accept
- **Then** Accept goes to the portal for each of the two IMS documents, both show as accepted, and nothing is sent for the purchase invoice.

**AC-3.28 · The portal refuses one document** · FR-3.19, FR-3.20 · Unhappy path
- **Given** the portal refuses the action for one of the two IMS documents
- **When** the reply arrives
- **Then** the set shows "Partly sent", the refused document keeps its earlier action with the portal's reason, and Retry sends only that document.

**AC-3.29 · Retry the refused document** · FR-3.20 · Happy path
- **Given** a set that shows "Partly sent"
- **When** the user clicks Retry and the portal accepts
- **Then** the set shows every document as sent.

**AC-3.30 · One document's return is filed** · FR-3.21 · Unhappy path
- **Given** one IMS document in the set belongs to a period whose GSTR-3B is filed
- **When** the user clicks Accept on the set
- **Then** the action is refused for the whole set, and the message names that document and the reason.

**AC-3.31 · A tagged invoice can't join a group** · FR-3.22 · Unhappy path
- **Given** a purchase invoice tagged "Matched in 2B"
- **When** the user tries to group it or link it, on screen or through the API
- **Then** it isn't offered, because it sits in Excluded, and the server refuses it.

**AC-3.32 · Accept a suggested group** · FR-3.23 · Happy path
- **Given** GSTR-2B has an invoice (tax ₹180) and a credit note (tax ₹36) from one supplier in Missing, and the purchase register has an invoice with tax ₹144 in Missing
- **When** the run finishes, and the user accepts the suggestion
- **Then** the suggestion offered to group the two GSTR-2B documents and link them to the purchase invoice, nothing changed before the user accepted, and now one "Forced match" row shows in Matched.

**AC-3.33 · Dismiss a suggestion** · FR-3.23 · Edge case
- **Given** a suggested group
- **When** the user dismisses it
- **Then** nothing changes, and the suggestion isn't shown again unless its documents change.

**AC-3.34 · A suggestion goes stale** · FR-3.23 · Unhappy path
- **Given** a colleague has linked one of the suggested documents
- **When** the user accepts the suggestion
- **Then** it's refused with "These documents have changed", and the suggestion is removed.

**AC-3.35 · Group and link by bulk upload** · FR-3.24 · Happy path
- **Given** a bulk force-match file where two GSTR-2B rows and one purchase row share Group ID "G1"
- **When** the file is processed
- **Then** the two GSTR-2B documents are grouped and linked to the purchase invoice as one "Forced match" row, and the results list G1 as done.

**AC-3.36 · A bulk group that breaks the rules** · FR-3.24 · Unhappy path
- **Given** the rows in one Group ID have different places of supply
- **When** the file is processed
- **Then** that group fails, the error file lists its rows with the reason, and the other groups go ahead.

### 9.4 Audit history (manual actions)

**AC-4.1 · See who accepted an invoice** · FR-4.1, FR-4.2, FR-4.4, FR-4.6 · Happy path
- **Given** a colleague accepted a Mismatch row
- **When** the user clicks the row's History icon
- **Then** a drawer opens, newest first. The top entry shows the date and time, the colleague, "Accept", Mismatch → Matched, Match Type → "Accepted", ITC Action Pending → Accept, and source "Screen". It appeared at the same moment the row moved.

**AC-4.2 · A row with no manual changes** · FR-4.4 · Empty state
- **Given** a row that no one has acted on since this release
- **When** the user opens its History
- **Then** it says "No changes yet".

**AC-4.3 · A bulk action** · FR-4.3 · Happy path
- **Given** the user accepts several rows in one bulk action
- **When** they open any of those rows' History
- **Then** each row has its own entry, and all the entries share one action ID.

**AC-4.4 · A bulk action where some rows fail** · FR-4.3 · Unhappy path
- **Given** some rows in a bulk action can't take it
- **When** the user opens their History
- **Then** the rows that changed show the entry as done, and the others show it as failed, with the reason.

**AC-4.5 · An IMS portal action** · FR-4.1 · Happy path
- **Given** an IMS vs PR user accepts a row, and the portal confirms it
- **When** the user opens its History
- **Then** the entry shows the action as sent and confirmed, with the portal's reference.

**AC-4.6 · The portal refuses the action** · FR-4.1 · Unhappy path
- **Given** the portal refuses an IMS action
- **When** the user opens the row's History
- **Then** the entry shows the action as failed, with the portal's message.

**AC-4.7 · A correction** · FR-4.5, FR-4.7 · Happy path
- **Given** the user accepted a row by mistake
- **When** they click Revert
- **Then** History keeps the Accept entry, and adds "Reverted: Accept", pointing to it.

**AC-4.8 · Trying to change an entry** · FR-4.5 · Permission
- **Given** an admin
- **When** they look for a way to edit or delete a history entry
- **Then** there's none on screen, and the server refuses any attempt to change or delete one.

**AC-4.9 · History can't be saved** · FR-4.6 · Unhappy path
- **Given** the history entry for an action can't be saved
- **When** the user takes the action
- **Then** the action fails too, the user sees "Couldn't save this change. Try again.", and nothing is half-saved.

**AC-4.10 · Revert after a Delink** · FR-4.7 · Unhappy path
- **Given** the last user entry on a row is a Delink
- **When** the user opens the row's actions
- **Then** Revert isn't offered.

**AC-4.11 · A colleague reads the history** · FR-4.8 · Happy path
- **Given** a colleague who can open the reconciliation
- **When** they open a row's History
- **Then** they see the same entries the user sees.

**AC-4.12 · No access to the GSTIN** · FR-4.8 · Permission
- **Given** a user without access to one of the reconciliation's GSTINs
- **When** they try to open the history of a row under that GSTIN, even through a link
- **Then** it's refused, and nothing from that row is shown.

**AC-4.13 · The audit feed still gets events** · FR-4.9 · Happy path
- **Given** the organisation-wide audit feed is on
- **When** the user accepts a row
- **Then** the feed receives the event, as today.

**AC-4.14 · The audit feed is down** · FR-4.9 · Edge case
- **Given** the organisation-wide audit feed is unavailable
- **When** the user accepts a row
- **Then** the action and its history entry still save, and the feed failure is logged for engineering.

**AC-4.15 · A change synced from another reconciliation** · FR-4.2 · Edge case
- **Given** action sync copies an Accept from a 2B vs PR reconciliation into a 2A vs PR one
- **When** the user opens that row's History in 2A vs PR
- **Then** the entry says "Synced from [reconciliation name]", and the 2B vs PR row keeps its own entry.

### 9.5 Return period shrinking

**AC-5.1 · Add the new month** · FR-5.1, FR-5.10 · Happy path
- **Given** a reconciliation covering April to August, with results, and nothing running
- **When** the user adds September and saves
- **Then** it saves, the next run includes September, and April to August keep their results.

**AC-5.2 · Edit during a run** · FR-5.1 · Unhappy path
- **Given** a run is queued or running
- **When** the user tries to add or remove a month
- **Then** they see "Edit after this run", and nothing changes.

**AC-5.3 · See what a removal will do** · FR-5.4 · Happy path
- **Given** April to September all have results
- **When** the user removes April and clicks Save
- **Then** a confirmation shows how many documents April releases, how many pairs break and how many manual actions are lost, and suggests Pending for this month instead. Nothing changes until they confirm.

**AC-5.4 · Cancel the removal** · FR-5.4 · Edge case
- **Given** the confirmation is showing
- **When** the user cancels
- **Then** nothing changes, and April stays in the reconciliation.

**AC-5.5 · Released rows leave every view** · FR-5.2 · Happy path
- **Given** the user confirmed removing April
- **When** the change is saved and the re-run finishes
- **Then** no April document appears in any bucket, count, Summary, Ledger or report of this reconciliation.

**AC-5.6 · Rejected April rows go too** · FR-5.2 · Edge case
- **Given** April had rows the user rejected, sitting in Excluded
- **When** April is removed
- **Then** they leave the Excluded drawer as well.

**AC-5.7 · A pair across the boundary** · FR-5.3 · Happy path
- **Given** an April GSTR-2B invoice is matched to a May purchase invoice
- **When** the user removes April on the GSTR side
- **Then** the May purchase invoice goes back to Missing, with ITC Action "Pending".

**AC-5.8 · A linked set across the boundary** · FR-5.3 · Edge case
- **Given** a linked set in which the GSTR-side group holds a May invoice and an April credit note
- **When** April is removed on the GSTR side
- **Then** the set breaks, and its May documents on both sides return to Missing as single rows.

**AC-5.9 · Rows wholly in kept months** · FR-5.3 · Happy path
- **Given** a pair with both documents in May
- **When** April is removed
- **Then** the pair keeps its bucket, Match Type and ITC Action.

**AC-5.10 · The re-run starts** · FR-5.5 · Happy path
- **Given** the user confirms the removal
- **When** the change saves
- **Then** a run for the kept months starts, and its status shows on the list.

**AC-5.11 · The re-run fails** · FR-5.5 · Unhappy path
- **Given** the re-run after a removal fails
- **When** the user opens the reconciliation
- **Then** the release still stands, the status shows Failed with the reason, and Retry runs it again.

**AC-5.12 · Add a released month back** · FR-5.6 · Happy path
- **Given** April was removed earlier
- **When** the user adds April back and runs
- **Then** each April document appears once, with no duplicates.

**AC-5.13 · Add it back during the re-run** · FR-5.6 · Unhappy path
- **Given** the re-run after the removal is still going
- **When** the user tries to add April back
- **Then** they see "Edit after this run".

**AC-5.14 · Released months are free** · FR-5.7 · Happy path
- **Given** April was released from reconciliation A
- **When** the user sets up reconciliation B for April, with the same GSTIN and recon type
- **Then** no clash is reported.

**AC-5.15 · Months still in use** · FR-5.7, FR-5.10 · Unhappy path
- **Given** reconciliation A still covers May
- **When** the user sets up reconciliation B for May, with the same GSTIN and recon type
- **Then** the clash message names the GSTIN, the side and the month.

**AC-5.16 · The change is in history** · FR-5.8 · Happy path
- **Given** the user removed April
- **When** anyone opens the reconciliation's history
- **Then** an entry shows who removed April, when, the months before and after, and the counts released.

**AC-5.17 · History of a released document** · FR-5.8 · Edge case
- **Given** a released April document had history entries
- **When** an admin exports the reconciliation's history
- **Then** those entries are still there.

**AC-5.18 · Remove a month through the API** · FR-5.9 · Happy path
- **Given** an API client sends an edit that removes April
- **When** the server applies it
- **Then** April is released and the rest re-checked, exactly as when the edit is made on screen.

**AC-5.19 · An API edit during a run** · FR-5.9 · Unhappy path
- **Given** a run is going
- **When** an API client sends an edit that removes a month
- **Then** it's refused with the same reason as on screen.

**AC-5.20 · Past the period limit** · FR-5.10 · Unhappy path
- **Given** adding a month would take the range past the limit
- **When** the user picks that month
- **Then** they're stopped before saving, with the reason and the limit shown.

### 9.6 Current month filter: Pending for this month

**AC-6.1 · The filter switches on in the second month** · FR-6.2, FR-6.3 · Happy path
- **Given** a reconciliation that ran in August, and has now run in September
- **When** the user opens the result
- **Then** the filter is on and reads "Pending for this month: Sep 2026", with no note about an older month.

**AC-6.2 · Only one month has run** · FR-6.2 · Empty state
- **Given** a reconciliation that has run only in September
- **When** the user opens the result
- **Then** the filter isn't shown.

**AC-6.3 · What shows and what's hidden** · FR-6.1, FR-6.4 · Happy path
- **Given** in August, invoice A was matched and accepted, invoice B was matched but kept Pending, and invoice C stayed Missing. In September, invoice D was matched.
- **When** the user opens All in September, with the filter on
- **Then** B, C and D show, A is hidden, and every bucket count and Summary follow the filter.

**AC-6.4 · A bucket with nothing pending** · FR-6.1 · Empty state
- **Given** the filter is on, and Mismatch has nothing pending
- **When** the user opens Mismatch
- **Then** it says "Nothing in this bucket is pending for this month".

**AC-6.5 · The reconciliation is behind the calendar** · FR-6.3 · Unhappy path
- **Given** it's October, and the reconciliation last ran for August
- **When** the user opens the result
- **Then** the filter works on August, and a note says it follows the latest run month and suggests adding the new month.

**AC-6.6 · A new month added but not run** · FR-6.3 · Edge case
- **Given** the user added September but hasn't run it
- **When** they open the result
- **Then** "this month" is still August until the September run finishes.

**AC-6.7 · An earlier match still Pending** · FR-6.4 · Edge case
- **Given** an invoice matched in August, with ITC Action "Pending"
- **When** the user opens September's view with the filter on
- **Then** it shows, and it stays visible until the user accepts it.

**AC-6.8 · Accept this month** · FR-6.5 · Happy path
- **Given** a Mismatch row in September
- **When** the user accepts it
- **Then** both halves get "Matched in: Sep 2026". The row stays visible in September, and is hidden once October has run.

**AC-6.9 · Halves from different months** · FR-6.5 · Edge case
- **Given** an August purchase entry matches a September GSTR-2B invoice
- **When** the September run matches them
- **Then** both halves get "Matched in: Sep 2026", whatever their own periods.

**AC-6.10 · Delink an earlier match** · FR-6.6 · Happy path
- **Given** a pair matched in August
- **When** the user delinks it in September
- **Then** both rows show in Missing under the filter. When the user links them again, they get "Matched in: Sep 2026".

**AC-6.11 · Revert this month's Accept** · FR-6.6 · Edge case
- **Given** the user accepted a Mismatch row in September
- **When** they click Revert
- **Then** the row goes back to Mismatch, loses the September month it had just been given, and still shows under the filter.

**AC-6.12 · An amendment for an earlier match** · FR-6.7 · Happy path
- **Given** an invoice matched in August, and its amendment (B2BA) arriving in September
- **When** the September run finishes
- **Then** the amendment shows as a new row this month, and the original moves to Excluded as "Amendment superseded".

**AC-6.13 · The superseded original** · FR-6.7 · Edge case
- **Given** the original from AC-6.12 in Excluded
- **When** the user opens it
- **Then** no actions are offered, and it isn't counted anywhere.

**AC-6.14 · Download this month** · FR-6.8 · Happy path
- **Given** the filter is on in All
- **When** the user clicks Download
- **Then** the file has exactly the rows on screen, and its name and heading mention the month.

**AC-6.15 · Download during a run** · FR-6.8 · Unhappy path
- **Given** a run is going
- **When** the user downloads the current-month file
- **Then** it uses the last completed run, and says so in the file.

**AC-6.16 · Rows matched before launch** · FR-6.9 · Happy path
- **Given** rows matched before this release
- **When** the one-time back-fill runs
- **Then** each system match gets the month of the run that matched it, and each user action gets the month of the last run before the action.

**AC-6.17 · A matched row with no month** · FR-6.9 · Unhappy path
- **Given** the back-fill couldn't give a row a month
- **When** the user turns on the filter
- **Then** the row shows under the filter, never hidden, and the back-fill log lists it.

### 9.7 Filters, search and remembered choices

**AC-7.1 · Come back to the list** · FR-7.1 · Happy path
- **Given** the user filtered the 2B list by one business unit, the current financial year and "Completed"
- **When** they open a result and come back
- **Then** the list shows the same filters and results.

**AC-7.2 · Remembered filters match nothing** · FR-7.1, FR-7.6 · Empty state
- **Given** the remembered filters now match no reconciliation
- **When** the user opens the list
- **Then** it says "No reconciliations match these filters" and offers Clear filters.

**AC-7.3 · Change rows per page** · FR-7.2 · Happy path
- **Given** the 2B list with filters applied
- **When** the user changes rows per page
- **Then** it stays on 2B reconciliations, with the same filters.

**AC-7.4 · Fewer pages after a filter change** · FR-7.2 · Edge case
- **Given** the user is on page 3
- **When** they change a filter, and the result has only one page
- **Then** the list shows page 1, with the new filter kept.

**AC-7.5 · Reopen Documents** · FR-7.3, FR-7.8 · Happy path
- **Given** yesterday the user left Documents on Mismatch, filtered to credit notes, sorted by date, at 50 rows per page
- **When** they open the same reconciliation today
- **Then** Documents opens exactly like that.

**AC-7.6 · A remembered bucket that no longer exists** · FR-7.3, FR-7.8 · Unhappy path
- **Given** a saved view from before this release points to the old "Accepted Records" bucket
- **When** the user opens Documents
- **Then** it opens on All, and the other saved filters that still apply are kept.

**AC-7.7 · Summary remembers each run** · FR-7.4 · Happy path
- **Given** the user filtered Summary for a run
- **When** they come back to that run
- **Then** Summary shows the same filters.

**AC-7.8 · A run with no saved filters** · FR-7.4 · Edge case
- **Given** the user switches to a run they haven't filtered before
- **When** Summary opens
- **Then** it uses the defaults, and doesn't carry over the other run's filters.

**AC-7.9 · Move between views** · FR-7.5 · Happy path
- **Given** the user filtered Documents by business unit, with Pending for this month on
- **When** they go to Ledger and then come back
- **Then** Ledger uses the same business unit and filter, and Documents is on the same bucket as before.

**AC-7.10 · A filter the other view doesn't have** · FR-7.5 · Edge case
- **Given** a Match Type filter is set in Documents
- **When** the user goes to Ledger and comes back
- **Then** Ledger ignores it, and Documents still has it.

**AC-7.11 · Clear filters** · FR-7.6 · Happy path
- **Given** a view with remembered filters
- **When** the user clicks Clear filters
- **Then** the view goes back to its defaults, and the defaults are what's remembered next time.

**AC-7.12 · Open a shared link** · FR-7.7 · Happy path
- **Given** the user's remembered bucket is Matched
- **When** they open a colleague's link to Missing
- **Then** Missing opens, as the link says.

**AC-7.13 · A shared link to a reconciliation I can't open** · FR-7.7 · Permission
- **Given** a link to a reconciliation the user has no access to
- **When** they open it
- **Then** they see "You don't have access to this reconciliation", and nothing from the link is remembered.

**AC-7.14 · Access to a GSTIN removed** · FR-7.8 · Unhappy path
- **Given** a remembered GSTIN filter, and the user's access to that GSTIN has since been removed
- **When** they open the list
- **Then** that filter is dropped quietly, the list shows only GSTINs they can access, and no error appears.

**AC-7.15 · Pick several invoice types** · FR-7.12 · Happy path
- **Given** the user is on Mismatch
- **When** they pick B2B and CDNR in the invoice type filter
- **Then** both types show together in one table.

**AC-7.16 · All invoice types** · FR-7.12 · Edge case
- **Given** the user picks "All invoice types"
- **When** a later run brings in a type that wasn't there before
- **Then** that type shows too, without the user changing the filter.

**AC-7.17 · Several match statuses at once** · FR-7.13 · Happy path
- **Given** the user is on Ledger
- **When** they pick Tax mismatch and Date mismatch in the match status filter
- **Then** rows with either status are counted and listed.

**AC-7.18 · No match status picked** · FR-7.13 · Edge case
- **Given** the user clears every value in the match status filter
- **When** the list reloads
- **Then** all rows show, because an empty filter means all.

**AC-7.19 · Find a supplier by GSTIN in Ledger** · FR-7.14 · Happy path
- **Given** Ledger is open
- **When** the user types a supplier's GSTIN into the supplier filter
- **Then** that supplier is offered and can be picked.

**AC-7.20 · Part of a GSTIN** · FR-7.14 · Edge case
- **Given** the supplier filter is open
- **When** the user types only part of a GSTIN
- **Then** every supplier whose GSTIN contains it is offered.

**AC-7.21 · Filter source rows by several results** · FR-7.15 · Happy path
- **Given** All is narrowed to purchase register rows
- **When** the user picks two match results in the filter
- **Then** only purchase rows with either result show.

**AC-7.22 · Only results that exist** · FR-7.15 · Empty state
- **Given** no purchase row has a particular match result
- **When** the user opens the filter
- **Then** that result isn't offered.

**AC-7.23 · Reorder and freeze columns** · FR-7.16 · Happy path
- **Given** Documents is open
- **When** the user drags "Supplier Name" next to "Supplier GSTIN" and freezes both
- **Then** the columns keep that order, and stay in view while the user scrolls sideways.

**AC-7.24 · Columns and filters in one place** · FR-7.16 · Happy path
- **Given** the user opens Table Settings
- **When** they switch on the "Accepted from" column and set a filter on it in the same panel
- **Then** the column appears, the filter applies, and a chip for it shows above the table.

**AC-7.25 · Hide a column that has a filter** · FR-7.16 · Edge case
- **Given** a filter is set on a column
- **When** the user hides that column
- **Then** the filter stays applied, and its chip says the column is hidden.

**AC-7.26 · Search for a number** · FR-7.17 · Happy path
- **Given** Documents is open
- **When** the user types a document number into the search box
- **Then** matching rows show with the text highlighted, and the search says how many it found.

**AC-7.27 · Search finds nothing** · FR-7.17 · Empty state
- **Given** no row contains the typed text
- **When** the search runs
- **Then** it says "No rows match '[text]'" and offers Clear search.

**AC-7.28 · Numbers with special characters** · FR-7.17 · Edge case
- **Given** a document number that contains "/" and "-"
- **When** the user searches for it
- **Then** the document is found.

**AC-7.29 · Bulk search by ID** · FR-7.18 · Happy path
- **Given** the user pastes a list of document IDs from a report
- **When** they run the bulk search, select all the results and click Accept
- **Then** exactly those documents show, and the Accept applies to every one that can take it.

**AC-7.30 · Some IDs aren't found** · FR-7.18 · Unhappy path
- **Given** the pasted list includes IDs that aren't in this reconciliation
- **When** the bulk search runs
- **Then** the found documents show, and a message lists the IDs that weren't found.

### 9.8 IMS vs PR linking restriction

**AC-8.1 · Tag an invoice matched in 2B** · FR-8.1, FR-8.2, FR-8.3, FR-8.8 · Happy path
- **Given** the first IMS vs PR run for a GSTIN, in September 2026, and a purchase invoice with return period June 2026 that is matched in the GSTIN's 2B vs PR reconciliation
- **When** the run finishes
- **Then** the invoice is tagged "Matched in 2B", its IMS Document Status is "Removed", it sits in the Excluded drawer with the 2B reference, and the Link picker doesn't list it.

**AC-8.2 · Accepted or rejected in 2B** · FR-8.2, FR-8.13 · Happy path
- **Given** three old purchase invoices: one the user accepted in 2B vs PR, one they rejected there, and one rejected on the purchase side only
- **When** the first IMS vs PR run finishes
- **Then** they're tagged "Accepted in 2B", "Rejected in 2B" and "Rejected in 2B".

**AC-8.3 · Exactly three months old** · FR-8.1, FR-8.4 · Edge case
- **Given** the first run is in September 2026
- **When** the lookup picks invoices
- **Then** June 2026 and earlier are looked up, and July and August go through normal matching.

**AC-8.4 · No 2B vs PR reconciliation** · FR-8.1, FR-8.4, FR-8.13 · Unhappy path
- **Given** the GSTIN has no 2B vs PR reconciliation
- **When** the first IMS vs PR run finishes
- **Then** nothing is tagged, every invoice goes through normal matching, and a banner suggests running 2B vs PR (banner to confirm).

**AC-8.5 · The same number twice in a year** · FR-8.1 · Unhappy path
- **Given** two purchase invoices with the same number in the same year, with different dates, and no single match for either in 2B vs PR
- **When** the lookup runs
- **Then** neither is tagged, and both go through normal matching.

**AC-8.6 · 2B vs PR doesn't cover the month** · FR-8.2, FR-8.4 · Edge case
- **Given** the 2B vs PR reconciliation doesn't include the invoice's month
- **When** the lookup runs
- **Then** the invoice isn't tagged, and goes through normal matching.

**AC-8.7 · A mismatch in 2B isn't tagged** · FR-8.13 · Edge case
- **Given** an old purchase invoice that sits in Mismatch, or Probable, in 2B vs PR
- **When** the lookup runs
- **Then** it isn't tagged, and goes through normal matching.

**AC-8.8 · A tagged invoice stays out of linking** · FR-8.3 · Unhappy path
- **Given** a tagged invoice
- **When** a user opens Find Match on an IMS record from the same supplier, or sends a link for the tagged invoice through the API
- **Then** the invoice isn't listed, and the link is refused.

**AC-8.9 · A recent invoice** · FR-8.4 · Happy path
- **Given** the first run is in September 2026, and a purchase invoice has return period August 2026
- **When** the run finishes
- **Then** it goes through normal IMS matching, whatever its state in 2B vs PR.

**AC-8.10 · The second run** · FR-8.5 · Happy path
- **Given** invoices were tagged on the first run
- **When** the reconciliation runs again
- **Then** no lookup runs, and the tags stay.

**AC-8.11 · An invoice that turns three months old later** · FR-8.5 · Edge case
- **Given** an invoice that was recent at the first run, and is now three months old
- **When** a later run finishes
- **Then** it isn't looked up, because the lookup runs on the first run only, and it keeps going through normal matching.

**AC-8.12 · Counts leave tagged invoices out** · FR-8.6 · Happy path
- **Given** there are tagged invoices in IMS vs PR
- **When** the user opens Summary and the buckets
- **Then** tagged invoices aren't counted anywhere in the four buckets.

**AC-8.13 · A report after tagging** · FR-8.6 · Edge case
- **Given** an invoice sat in Missing before the first run tagged it
- **When** the user downloads the Missing report
- **Then** the tagged invoice isn't in the file.

**AC-8.14 · GSTR-3B unchanged** · FR-8.7 · Happy path
- **Given** there are tagged invoices in IMS vs PR
- **When** the user runs GSTR-3B autofill
- **Then** the numbers are the same as without the tags, because autofill reads 2B vs PR only.

**AC-8.15 · Rejected in 2B isn't claimed** · FR-8.7 · Edge case
- **Given** an invoice tagged "Rejected in 2B"
- **When** GSTR-3B autofill runs
- **Then** it isn't claimed, following its rejection in 2B vs PR.

**AC-8.16 · See tagged invoices in Excluded** · FR-8.8 · Happy path
- **Given** there are tagged invoices
- **When** the user opens the Excluded drawer
- **Then** each one shows its tag and the 2B reference: 2B document number, period and reconciliation.

**AC-8.17 · Actions on a tagged invoice** · FR-8.8, FR-8.10 · Unhappy path
- **Given** a tagged invoice in Excluded
- **When** the user opens its actions
- **Then** only Unflag is offered, and the portal actions are disabled with "Already settled via GSTR-2B".

**AC-8.18 · Unflag** · FR-8.9 · Happy path
- **Given** a tagged invoice the user believes is wrong
- **When** they click Unflag
- **Then** it returns to Missing, and goes through normal matching from the next run.

**AC-8.19 · An unflagged invoice on later runs** · FR-8.9 · Edge case
- **Given** the user unflagged an invoice
- **When** a later lookup runs, and its 2B state still qualifies
- **Then** it isn't tagged again.

**AC-8.20 · A bulk portal action with tagged invoices** · FR-8.10 · Unhappy path
- **Given** a selection that includes tagged invoices
- **When** the user sends Accept to the portal
- **Then** the tagged invoices are skipped, and a message says how many were skipped.

**AC-8.21 · A portal action on an untagged row** · FR-8.10 · Happy path
- **Given** an untagged IMS vs PR row
- **When** the user accepts it
- **Then** the action goes to the portal as usual.

**AC-8.22 · A real IMS record wins** · FR-8.11 · Happy path
- **Given** an old purchase invoice that's matched in 2B vs PR and also has a real IMS record
- **When** the first run finishes
- **Then** it isn't tagged, and matches the IMS record as usual.

### 9.9 Live report status (Centrifugo)

**AC-9.1 · A report is ready** · FR-9.1 · Happy path
- **Given** the user asked for a report
- **When** it finishes
- **Then** its status turns to Ready by itself, and a notice says the report is ready to download.

**AC-9.2 · The report service is down** · FR-9.1 · Unhappy path
- **Given** the report service is unavailable
- **When** the user asks for a report
- **Then** it shows Failed, with Retry, instead of "available soon".

**AC-9.3 · A retried report updates by itself** · FR-9.1 · Happy path
- **Given** a report that failed
- **When** the user clicks Retry
- **Then** the same card moves to Generating and then Ready, without a reload.

**AC-9.4 · No access, no updates** · FR-9.2 · Permission
- **Given** a user without access to a reconciliation
- **When** their screen tries to subscribe to its report updates
- **Then** the server refuses, and no update reaches them.

**AC-9.5 · Updates for my reconciliations only** · FR-9.2 · Happy path
- **Given** a user who can open two of five reconciliations
- **When** reports finish in all five
- **Then** they receive updates for their two only.

**AC-9.6 · Messages carry IDs only** · FR-9.3 · Happy path
- **Given** a report's status changes
- **When** the live message is sent
- **Then** it holds only IDs, the state and counts: no GSTIN, invoice number, supplier name or email.

**AC-9.7 · Details come from the normal API** · FR-9.3 · Edge case
- **Given** a message says a report is ready
- **When** the Reports drawer shows it
- **Then** the card's details, such as its GSTINs and periods, are loaded through the normal API, never from the message.

**AC-9.8 · The connection drops** · FR-9.4, FR-9.5 · Unhappy path
- **Given** the user's live connection drops while a report is generating
- **When** the page notices
- **Then** the Reports drawer shows "Live updates paused" with Refresh, and Refresh loads the latest status.

**AC-9.9 · The connection comes back** · FR-9.4 · Happy path
- **Given** the connection was lost for a while
- **When** it comes back
- **Then** the drawer loads the current status once, with no burst of old messages.

**AC-9.10 · Refresh at any time** · FR-9.5 · Happy path
- **Given** live updates are working
- **When** the user clicks Refresh
- **Then** the Reports drawer reloads the latest status, as today.

### 9.10 Landing page and result flow

**AC-10.1 · Two tabs** · FR-10.1 · Happy path
- **Given** the user opens GSTR-2B Reconciliation
- **When** the page loads
- **Then** it shows two tabs, Configuration and View Results, and no separate Summary, Ledger or Document tabs on top.

**AC-10.2 · An old tab link** · FR-10.1, FR-10.17 · Edge case
- **Given** a saved link to the old Summary View tab
- **When** the user opens it
- **Then** it redirects to View Results → Summary for that run, or to Configuration if the run no longer exists.

**AC-10.3 · Open where I left off** · FR-10.2 · Happy path
- **Given** the user last viewed reconciliation B
- **When** they open View Results
- **Then** reconciliation B's results load.

**AC-10.4 · A first visit** · FR-10.2 · Empty state
- **Given** the user has never viewed a result
- **When** they open View Results
- **Then** the organisation's most recently run reconciliation loads. If none has ever run, the tab says "No results yet. Run a reconciliation to see results." with a link to Configuration.

**AC-10.5 · Read the list** · FR-10.3, FR-10.19 · Happy path
- **Given** the organisation has reconciliations
- **When** the user opens Configuration
- **Then** each row shows its name and recon type, business units, both periods, last run, next run, status, and who created it and when.

**AC-10.6 · Search the list by GSTIN** · FR-10.3 · Happy path
- **Given** several reconciliations cover different GSTINs
- **When** the user searches for one GSTIN
- **Then** only reconciliations that include that GSTIN show.

**AC-10.7 · Search matches nothing** · FR-10.3, FR-10.19 · Empty state
- **Given** no reconciliation matches the search or filters
- **When** the list reloads
- **Then** it says "No reconciliations match these filters" and offers Clear filters.

**AC-10.8 · Row actions** · FR-10.4, FR-10.18 · Happy path
- **Given** a user with every permission, on a completed reconciliation
- **When** they look at its row
- **Then** they see View result, Re-run, and a menu with View set-up, Edit, Bulk action, Reconciliation log, History and Delete.

**AC-10.9 · No permission to run** · FR-10.4, FR-10.18 · Permission
- **Given** a user without the run permission
- **When** they look at a row
- **Then** Run now isn't shown, and the server refuses a run request from them anyway.

**AC-10.10 · A reconciliation that has never run** · FR-10.5 · Edge case
- **Given** a reconciliation that has never run
- **When** the user looks at its row
- **Then** the status reads "Not run yet", View result is off with "Run this reconciliation to see results", and Run now, Edit and Delete are on.

**AC-10.11 · A running reconciliation** · FR-10.5 · Unhappy path
- **Given** a reconciliation is running
- **When** the user looks at its row
- **Then** the status reads "Running" with the step, Run now, Edit and Delete are off, and View result shows the last completed result with a banner.

**AC-10.12 · A failed run** · FR-10.5 · Unhappy path
- **Given** a reconciliation's last run failed
- **When** the user looks at its row
- **Then** the status reads "Failed" with the reason and a log link, and Retry, Edit and Delete are on.

**AC-10.13 · A completed reconciliation** · FR-10.5 · Happy path
- **Given** a reconciliation's last run completed
- **When** the user looks at its row
- **Then** the status reads "Completed" with the finish time, and View result, Re-run, Edit and Delete are on.

**AC-10.14 · Summary opens at once** · FR-10.6 · Happy path
- **Given** a completed reconciliation
- **When** the user clicks View result
- **Then** Summary opens for that run with its GSTINs, periods and all document types applied, and there's no Submit.

**AC-10.15 · The run is gone** · FR-10.6 · Unhappy path
- **Given** a link to a run that was deleted
- **When** the user opens it
- **Then** they see "This reconciliation isn't available" with a way back, and no other run loads.

**AC-10.16 · Results during a re-run** · FR-10.7 · Happy path
- **Given** a re-run is going
- **When** the user opens the results
- **Then** the last completed run shows with a banner saying when it finished, actions are off, and after the run ends, Refresh shows the new result.

**AC-10.17 · Results after a failed run** · FR-10.7 · Unhappy path
- **Given** the latest run failed
- **When** the user opens the results
- **Then** the last completed run shows, with a banner naming the failure and linking to the log.

**AC-10.18 · The header** · FR-10.8 · Happy path
- **Given** a 2B vs PR result is open
- **When** the user scrolls down
- **Then** the header stays in view, with the name, recon type, business units, both periods and the last run, plus Re-run, Reports and Reconciliation log.

**AC-10.19 · The header in a sales recon** · FR-10.8 · Edge case
- **Given** a GSTR-1 vs Sales result is open
- **When** the user looks at the header
- **Then** it shows the sales register and GSTR-1 periods, and there's no Review & prepare Table 4 in any recon in phase 1.

**AC-10.20 · Read Summary** · FR-10.9 · Happy path
- **Given** a completed run
- **When** Summary opens
- **Then** it shows a row for each bucket and sub-type and a Total. Each row has documents and tax for the GSTR side and the PR side, the tax difference, the share of total tax, and View.

**AC-10.21 · A negative difference** · FR-10.9 · Edge case
- **Given** a row where the PR tax is higher than the GSTR tax
- **When** Summary shows the difference
- **Then** it has a minus sign as well as a colour.

**AC-10.22 · Each side counts its own documents** · FR-10.10 · Happy path
- **Given** a run with 3 matched pairs, 1 document Missing in PR and 2 Missing in 2B
- **When** Summary opens
- **Then** the GSTR side totals 4 documents and the PR side 5. The Missing row shows 1 on the GSTR side and 2 on the PR side.

**AC-10.23 · PR-only rows never reach the GSTR column** · FR-10.10 · Unhappy path
- **Given** Missing in 2B holds some purchase register documents
- **When** Summary adds up the Missing row and the Total
- **Then** those documents count on the PR side only, never in the GSTR column.

**AC-10.24 · Summary's download matches the screen** · FR-10.11 · Happy path
- **Given** Summary with some filters applied
- **When** the user downloads it
- **Then** the file has exactly the numbers on screen.

**AC-10.25 · Excluded rows stay out of Summary** · FR-10.11 · Edge case
- **Given** the run has Excluded rows
- **When** Summary opens
- **Then** they're in no row or total, and the Excluded link opens the drawer.

**AC-10.26 · View opens the bucket** · FR-10.12 · Happy path
- **Given** Summary shows 12 documents in Tax mismatch
- **When** the user clicks View on that row
- **Then** Documents opens on Mismatch, filtered to Tax mismatch, showing 12 documents.

**AC-10.27 · View with Pending for this month on** · FR-10.12 · Edge case
- **Given** Pending for this month is on in Summary
- **When** the user clicks View on a row
- **Then** Documents opens with the filter still on, and the same count.

**AC-10.28 · Filters carry across views** · FR-10.13 · Happy path
- **Given** the user filtered Summary to one business unit
- **When** they move to Ledger and then Documents
- **Then** both use the same business unit.

**AC-10.29 · A period outside the run** · FR-10.13 · Unhappy path
- **Given** a run covering April to September
- **When** the user opens the period filter
- **Then** only April to September can be picked.

**AC-10.30 · Ledger covers the run** · FR-10.14 · Happy path
- **Given** a run with three GSTINs
- **When** the user opens Ledger
- **Then** suppliers from all three GSTINs show without a Submit, and Ledger's totals equal Summary's for the same filters.

**AC-10.31 · A supplier with only Excluded rows** · FR-10.14 · Edge case
- **Given** a supplier whose only documents are in Excluded
- **When** the user opens Ledger
- **Then** that supplier isn't listed.

**AC-10.32 · Email suppliers** · FR-10.15 · Happy path
- **Given** the user selects suppliers in Ledger
- **When** they click Send email to supplier
- **Then** the mails are queued, and each send is logged.

**AC-10.33 · A supplier without an email address** · FR-10.15 · Unhappy path
- **Given** the selection includes an unregistered supplier and one with no email address
- **When** the user sends the emails
- **Then** those two are skipped, and a warning says how many were skipped and why.

**AC-10.34 · Results still loading** · FR-10.16 · Happy path
- **Given** the results are still being prepared
- **When** the user opens them
- **Then** placeholder rows and counts show instead of zeros, Download stays off, and the real values replace the placeholders when they arrive.

**AC-10.35 · The next page loading** · FR-10.16 · Edge case
- **Given** the user moves to page 2 of a bucket
- **When** it loads
- **Then** placeholder rows show in the table, and the rest of the page stays as it was.

**AC-10.36 · Share a view** · FR-10.17 · Happy path
- **Given** the user is on Mismatch with a filter applied
- **When** a colleague opens the link the user copied
- **Then** the same view opens, and the link holds IDs only, with no GSTINs or invoice numbers.

**AC-10.37 · Access to some GSTINs only** · FR-10.18 · Permission
- **Given** a reconciliation covers five GSTINs, and the user can access two of them
- **When** they open it
- **Then** they see only their two GSTINs' data, and a note says some GSTINs are hidden.

**AC-10.38 · No reconciliations yet** · FR-10.19 · Empty state
- **Given** a new organisation with no reconciliations
- **When** the user opens Configuration
- **Then** a short message offers New reconciliation, or no button if they can't create one.

**AC-10.39 · The intro banner** · FR-10.24 · Happy path
- **Given** a user opens a recon type page for the first time after the release
- **When** the page loads
- **Then** the intro banner explains the new flow, and when they dismiss it, it's gone.

**AC-10.40 · After dismissing the banner** · FR-10.24 · Edge case
- **Given** the user dismissed the banner
- **When** they come back on another day
- **Then** it stays hidden for them, while a colleague who hasn't dismissed it still sees it.

### 9.11 Set-up page

**AC-11.1 · Create a reconciliation** · FR-11.1 · Happy path
- **Given** the user fills in business units, financial year, both periods and a schedule
- **When** they click Save
- **Then** the reconciliation is created and appears at the top of the list.

**AC-11.2 · Set up IMS vs PR** · FR-11.1 · Edge case
- **Given** the user sets up an IMS vs PR reconciliation
- **When** the set-up opens
- **Then** it asks for the IMS period in place of the GSTR-2B period, and every other field works the same way.

**AC-11.3 · Labels explain themselves** · FR-11.2 · Happy path
- **Given** the set-up is open
- **When** the user hovers over "Tax amount tolerance (₹)"
- **Then** a plain explanation of the field shows.

**AC-11.4 · Old wording is gone** · FR-11.2 · Edge case
- **Given** the set-up is open
- **When** QA reads every label
- **Then** none says "FTP", "API" or "buffer".

**AC-11.5 · A mistake caught before saving** · FR-11.3 · Unhappy path
- **Given** the user picks an end month before the start month
- **When** they look at the form
- **Then** the field shows an error, and Save stays off until it's fixed.

**AC-11.6 · A valid set-up saves** · FR-11.3 · Happy path
- **Given** every field is valid
- **When** the user clicks Save
- **Then** it saves without an error.

**AC-11.7 · Auto-refresh on the 30th** · FR-11.3 · Edge case
- **Given** the user picks the 30th for auto-refresh
- **When** they look at the field
- **Then** it says "Pick a day from the 14th to the 28th, or Last day of month."

**AC-11.8 · A clash** · FR-11.4, FR-11.5 · Unhappy path
- **Given** another GSTR-2B vs PR reconciliation already covers June for one of the chosen GSTINs
- **When** the user saves
- **Then** the message names the GSTIN, the side and the month, and offers to open the other reconciliation, extend it, or change this one.

**AC-11.9 · Different recon types don't clash** · FR-11.4 · Happy path
- **Given** a 2B vs PR reconciliation for a GSTIN and months
- **When** the user sets up IMS vs PR for the same GSTIN and months
- **Then** it saves.

**AC-11.10 · Drop the clashing GSTIN** · FR-11.5 · Happy path
- **Given** a multi-GSTIN set-up where one GSTIN clashes
- **When** the user drops that GSTIN from the message
- **Then** the set-up saves for the other GSTINs.

**AC-11.11 · Segregate GSTINs** · FR-11.6 · Happy path
- **Given** "segregate GSTINs" is on for three GSTINs
- **When** the user saves
- **Then** three reconciliations are created, and the user sees the list.

**AC-11.12 · One of them fails** · FR-11.6 · Unhappy path
- **Given** one of the three can't be created
- **When** the user saves
- **Then** none is created, and the reason is shown.

**AC-11.13 · The recon type is fixed** · FR-11.7 · Happy path
- **Given** a 2B vs PR reconciliation
- **When** the user opens Edit
- **Then** the recon type shows as read-only.

**AC-11.14 · Changing the recon type through the API** · FR-11.7 · Unhappy path
- **Given** an API client sends an edit that changes the recon type
- **When** the server receives it
- **Then** the edit is refused.

**AC-11.15 · Edit when nothing is running** · FR-11.8 · Happy path
- **Given** no run is queued or running
- **When** the user changes the schedule and saves
- **Then** it saves.

**AC-11.16 · Edit during a run** · FR-11.8 · Unhappy path
- **Given** a run is going
- **When** the user clicks Edit
- **Then** they see "Edit after this run".

**AC-11.17 · Two people edit** · FR-11.8 · Unhappy path
- **Given** a colleague saved changes while the user was editing
- **When** the user saves
- **Then** the save is refused with "Changed by [user] at [time]", and the user can reload.

**AC-11.18 · A monthly schedule** · FR-11.9 · Happy path
- **Given** a monthly schedule on the 5th at 10:00
- **When** the 5th comes
- **Then** the run starts at 10:00, and the list shows the next run as the 5th of next month.

**AC-11.19 · A skipped slot** · FR-11.9 · Unhappy path
- **Given** a scheduled slot can't run
- **When** the slot passes
- **Then** the skip is logged with its reason, the list shows why, and the next slot still runs.

**AC-11.20 · Run now** · FR-11.10 · Happy path
- **Given** a completed reconciliation
- **When** the user clicks Run now
- **Then** its row turns to Queued once the server confirms, with a run ID.

**AC-11.21 · Two clicks** · FR-11.10 · Unhappy path
- **Given** a run has just started
- **When** someone clicks Run now again
- **Then** no second run starts, and they see "Already running, started by [user]".

**AC-11.22 · Wait for the ERP import** · FR-11.11 · Happy path
- **Given** an ERP import is still going when a run starts
- **When** the import finishes
- **Then** the run carries on with the imported data.

**AC-11.23 · The ERP import fails** · FR-11.11 · Unhappy path
- **Given** the ERP import fails
- **When** the run reaches that step
- **Then** the run stops with a clear message, and no results change.

**AC-11.24 · The run's steps** · FR-11.12 · Happy path
- **Given** a run is going
- **When** the user watches it
- **Then** the step shows in plain words, and Completed appears only once the results are rebuilt.

**AC-11.25 · A step takes too long** · FR-11.12 · Unhappy path
- **Given** a step goes past its time limit
- **When** the limit passes
- **Then** the run is marked Failed, with the reason.

**AC-11.26 · Act during a run** · FR-11.13 · Unhappy path
- **Given** a run is going
- **When** the user tries to accept a row
- **Then** the action is refused with "A run is in progress. Try again when it finishes."

**AC-11.27 · Results switch in when ready** · FR-11.13 · Happy path
- **Given** a re-run is going
- **When** the user looks at the results
- **Then** they see the previous complete results, never empty or half-built buckets, until the new ones are complete.

**AC-11.28 · Delete with an OTP** · FR-11.14 · Happy path
- **Given** a reconciliation with nothing running
- **When** the user confirms, enters the OTP and deletes
- **Then** the deletion runs as a tracked job, and the reconciliation leaves the list when it's done.

**AC-11.29 · Delete while a report builds** · FR-11.14 · Unhappy path
- **Given** a report is generating for the reconciliation
- **When** the user tries to delete it
- **Then** Delete is blocked, with the reason.

**AC-11.30 · No delete permission** · FR-11.15 · Permission
- **Given** a user without the delete permission
- **When** they open the row menu
- **Then** Delete isn't shown, and the server refuses a delete from them.

**AC-11.31 · IMS vs PR permissions** · FR-11.15 · Happy path
- **Given** an admin sets permissions
- **When** they grant IMS vs PR access to a user
- **Then** that user can open IMS vs PR, independently of their 2B and 2A access.

**AC-11.32 · Fetch IMS data during set-up** · FR-11.22 · Happy path
- **Given** an IMS vs PR set-up with a verified GST portal session
- **When** the user starts the IMS fetch
- **Then** progress shows, and then a success message with the periods fetched.

**AC-11.33 · The portal session has expired** · FR-11.22 · Unhappy path
- **Given** the GST portal session for the GSTIN has expired
- **When** the user starts the IMS fetch
- **Then** the OTP screen opens, and once the OTP is verified, the fetch can be retried.

### 9.12 Turn off Probable Match

**AC-12.1 · Turn it on** · FR-12.1, FR-12.2 · Happy path
- **Given** a reconciliation's set-up
- **When** the user ticks "Turn off Probable Match" in Edit set-up and saves
- **Then** the help text shows below the checkbox, it saves, and a note says it applies from the next run.

**AC-12.2 · Unticked by default** · FR-12.1 · Edge case
- **Given** a new or existing reconciliation
- **When** the user opens its set-up
- **Then** the checkbox is unticked, and results work as today.

**AC-12.3 · Change it during a run** · FR-12.2 · Unhappy path
- **Given** a run is going
- **When** the user tries to change the checkbox
- **Then** they see "Edit after this run".

**AC-12.4 · A run with Probable off** · FR-12.3 · Happy path
- **Given** the checkbox is ticked
- **When** the reconciliation runs
- **Then** near-matches stay in Missing on both sides, and exact matches and accept rules work as usual.

**AC-12.5 · The 180-day reversal still runs** · FR-12.3 · Edge case
- **Given** a 2B vs PR reconciliation with the checkbox ticked
- **When** it runs
- **Then** the 180-day ITC reversal runs as today.

**AC-12.6 · Old Probable pairs split** · FR-12.4 · Happy path
- **Given** a Probable pair from the last run that no one has acted on
- **When** the next run finishes with the checkbox ticked
- **Then** both halves are back in Missing.

**AC-12.7 · Acted-on Probable pairs stay** · FR-12.4 · Edge case
- **Given** Probable pairs that were accepted, rejected or linked
- **When** the next run finishes with the checkbox ticked
- **Then** they stay as they are.

**AC-12.8 · The result says it's off** · FR-12.5 · Happy path
- **Given** the checkbox is ticked and the run has finished
- **When** the user opens the result
- **Then** a "Probable Match: Off" tag shows, and the Probable count reads 0, with a tooltip explaining why.

**AC-12.9 · Turn it back on** · FR-12.5 · Edge case
- **Given** the user unticks the checkbox
- **When** the next run finishes
- **Then** Probable pairs are made again, and the tag is gone.

### 9.13 Same invoice across financial years

**AC-13.1 · The same invoice, dated in another year** · FR-13.1, FR-13.4 · Happy path
- **Given** a purchase invoice dated 31 March 2026, and a GSTR-2B invoice dated 1 April 2026 with the same number, GSTINs and values
- **When** the reconciliation runs
- **Then** they pair in Mismatch as a Date mismatch labelled "Different financial year", and the row shows both dates with their financial years.

**AC-13.2 · Values differ too** · FR-13.1, FR-13.3 · Unhappy path
- **Given** the same number and GSTINs in two different years, with different taxable values
- **When** the reconciliation runs
- **Then** both stay in Missing.

**AC-13.3 · A date is missing** · FR-13.1, FR-13.4 · Edge case
- **Given** one side has no document date
- **When** the reconciliation runs
- **Then** no "Different financial year" pair is made, and both stay where normal matching puts them.

**AC-13.4 · Auto-accept doesn't clear it** · FR-13.2 · Edge case
- **Given** the invoice-date auto-accept rule is on
- **When** a "Different financial year" pair is made
- **Then** it stays in Mismatch with ITC Action "Pending".

**AC-13.5 · Accept the pair** · FR-13.2 · Happy path
- **Given** a "Different financial year" pair
- **When** the user clicks Accept
- **Then** it moves to Matched as Accepted.

**AC-13.6 · Numbers that restart each year** · FR-13.3 · Happy path
- **Given** two different invoices numbered "INV-1" from the same supplier, one per financial year, with different values
- **When** the reconciliation runs
- **Then** they aren't paired with each other.

**AC-13.7 · Link across years by hand** · FR-13.5 · Happy path
- **Given** two Missing documents dated in different financial years
- **When** the user links them
- **Then** the link is allowed, and they show as "Forced match".

**AC-13.8 · A cross-year link in IMS vs PR** · FR-13.5 · Edge case
- **Given** an IMS vs PR reconciliation and two Missing documents from different years
- **When** the user links them
- **Then** the link is allowed (to confirm, §14).

### 9.14 IMS vs PR actions

**AC-14.1 · Set a credit note's ITC reduction with the action** · FR-14.1, FR-14.2 · Happy path
- **Given** an IMS vs PR credit note row where the portal allows a reduction
- **When** the user picks Accept, sets ITC Reduction to Yes, enters the declared amounts and a remark, and submits
- **Then** the action, the reduction and the remark are saved together, and they're still there after a reload.

**AC-14.2 · A B2B invoice row** · FR-14.1 · Edge case
- **Given** an IMS vs PR B2B invoice row
- **When** the user opens its IMS action controls
- **Then** there are no ITC reduction or remarks fields.

**AC-14.3 · A value set earlier** · FR-14.2 · Edge case
- **Given** the credit note's reduction was set earlier in the IMS module
- **When** the user opens the row in IMS vs PR
- **Then** the value is prefilled.

**AC-14.4 · The IMS action fails** · FR-14.2 · Unhappy path
- **Given** the portal refuses the IMS action
- **When** the user submits it with a reduction
- **Then** neither the action nor the reduction is saved, and the portal's message shows.

**AC-14.5 · Values that break the rules** · FR-14.3 · Unhappy path
- **Given** the user enters a CGST that differs from the SGST
- **When** they submit
- **Then** nothing is saved, and the same message as in the IMS module shows.

**AC-14.6 · Values within the rules** · FR-14.3 · Happy path
- **Given** equal CGST and SGST, and a declared amount within the invoice's tax
- **When** the user submits
- **Then** the values are saved.

**AC-14.7 · Upload the IMS bulk file** · FR-14.4 · Happy path
- **Given** the IMS module's bulk CSV, filled in for several credit notes
- **When** the user uploads it from IMS vs PR
- **Then** the reductions and remarks are set, with the same results screen as in the IMS module.

**AC-14.8 · A bulk file with bad rows** · FR-14.4 · Unhappy path
- **Given** the file has rows that fail the checks
- **When** it's processed
- **Then** the good rows are saved, and the bad rows come back with the same messages as in the IMS module.

**AC-14.9 · One record in both places** · FR-14.5 · Happy path
- **Given** the user sets a reduction in IMS vs PR
- **When** they open the same credit note in the IMS module
- **Then** it shows the same value.

**AC-14.10 · Changed in the IMS module meanwhile** · FR-14.5 · Edge case
- **Given** a colleague changed the value in the IMS module after the user opened the row
- **When** the user saves
- **Then** the save is refused as changed, and the latest value shows.

**AC-14.11 · The Upload toggle** · FR-14.6 · Happy path
- **Given** the user selects rows in IMS vs PR
- **When** the floating action bar shows
- **Then** it has the Upload toggle, and with it on, the actions go to the portal when applied.

**AC-14.12 · Upload toggle off** · FR-14.6 · Edge case
- **Given** the Upload toggle is off
- **When** the user applies an action
- **Then** the action is saved but not sent to the portal, and the row shows "Not uploaded" until the user uploads it (to confirm with design).

**AC-14.13 · Upload a selection across pages** · FR-14.7 · Happy path
- **Given** the user selected rows across several pages
- **When** they upload them to the portal
- **Then** one status shows for the whole selection, moving from In progress to Completed, without a reload.

**AC-14.14 · Some fail, or it times out** · FR-14.7 · Unhappy path
- **Given** some invoices in the upload fail, or the portal doesn't answer in time
- **When** the upload ends
- **Then** the failed invoices are listed with the reason, or a timeout message shows and the status can be checked again.

## 10. Edge cases and error handling

Edge cases that already have an acceptance criterion in §9 aren't repeated here.

### 10.1 Bucket optimisation: APIs and reports

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-1.1 | A re-run starts while the user is acting | Blocks actions until the run finishes | "A run is in progress. Try again when it finishes." | FR-1.11, FR-11.13 |
| EX-1.2 | The invoice was replaced or removed after the page loaded | Refuses the action | "This row has changed. Refresh to see the latest." | FR-1.5, FR-1.6 |
| EX-1.3 | Duplicate copies match the row the user picked | Refuses the action | "Duplicate rows found for this invoice." | FR-1.5 |
| EX-1.4 | Accept on an invoice whose ITC Status is Ineligible | Allows it and records it; ITC Status stays as the data says. *To confirm* | The row moves to Matched, still marked Ineligible | FR-1.5 |
| EX-1.5 | Accept on a pair with a gap far beyond tolerance | Shows a warning, but lets the user go ahead. *To confirm* | "The values differ by ₹[amount]. Accept anyway?" | FR-1.5 |
| EX-1.6 | An invoice changes at source after the user acted on it | Keeps the action, and flags the row. *To confirm* | A "Changed after action" flag, and the row shows for review | FR-1.11 |
| EX-1.7 | An invoice is removed at source after the user acted on it | Marks it and leaves it out of counts. *To confirm* | A "Removed at source" label | FR-1.11 |
| EX-1.8 | An amendment arrives for an invoice the user accepted or linked | Moves the original to Excluded as "Amendment superseded", and reconciles the amendment fresh. *To confirm* | A notice naming the invoice | FR-1.11 |
| EX-1.9 | The IMS action is already on the portal | Doesn't send it again | "Already uploaded." For a mixed selection, the user is asked whether to go on with the rest. | FR-1.13 |
| EX-1.10 | The GSTIN's portal session has expired | Refuses the whole action | "Reconnect this GSTIN to the GST portal, then try again." | FR-1.13 |
| EX-1.11 | The portal accepts some rows of a push and refuses others | The accepted rows take the new action; the refused rows keep the old one, and only they are retried | Each refused row shows the portal's reason | FR-1.13 |
| EX-1.12 | A report is requested during a run | Waits for the run to end | The report says which run it came from | FR-1.17 |
| EX-1.13 | Rows change while a report is being built | Builds the file as it was at the start | The file shows the time it was taken from | FR-1.17 |
| EX-1.14 | A filter value is unknown or badly formatted | Rejects that filter, and the list keeps working | "Invalid filter: [name]" | FR-1.16 |
| EX-1.15 | The user doesn't have the right to an action | Hides or disables the action, and the server refuses it | The reason, on hover | FR-1.4 |
| EX-1.16 | A row was accepted through a bulk file or action sync | Records the bucket it was in at that moment | "Accepted from" shows that bucket, and History shows the source | FR-1.22 |
| EX-1.17 | Select all picks a very large number of rows | Asks the user to confirm the count before acting | "Apply to [count] rows?" | FR-1.27 |

### 10.2 B2B ↔ debit note linking

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-2.1 | The supplier amended the debit note | Tries the amended note; the superseded one stays in Excluded | The match shows the amended note | FR-2.4 |
| EX-2.2 | The supplier's name is spelt differently ("Pvt Ltd" vs "Private Limited") and the name row is ticked | Doesn't match the pair | Both stay in Missing. Help text on the name row warns about this | FR-2.12 |
| EX-2.3 | In IMS vs PR, the supplier hasn't filed | Follows the same supplier-filing rule as other matches | As for other matches | FR-2.1 |
| EX-2.4 | A B2B invoice arrives after its purchase invoice was matched to a debit note | Keeps the existing match, because Matched rows are kept on re-run | The new B2B invoice sits in Missing, and the user can delink and link the right pair | FR-2.1, FR-1.11 |
| EX-2.5 | One debit note covers several purchase invoices | Doesn't match; this pass is one-to-one | All stay in Missing, and the user can group them and link the group (§8.3) | FR-2.1 |
| EX-2.6 | The user tries to link a credit note to a debit note | Refuses it, unless the note-type swap setting is on | "Credit notes can't be linked to debit notes." | FR-2.15 |

### 10.3 Group force match

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-3.1 | The user picks one row, rows from both sides, or the same row twice | Refuses Group | The reason, for example "Pick documents from one side only." | FR-3.1 |
| EX-3.2 | The user tries to group a row that's in Mismatch | Refuses it | "Delink this row first, then group it in Missing." | FR-3.1 |
| EX-3.3 | A group nets to zero or less | Allows it, because amounts aren't checked | The net amount as it is | FR-3.3 |
| EX-3.4 | An amendment replaces a document in a linked set | Flags the set. *To confirm* | A flag on the set, so the user can delink it and link the amendment | FR-3.10 |
| EX-3.5 | Refreshing last month's GSTR-2B drops a grouped document | Removes that document and splits the rest into single rows, as today | A notice that the group was split | FR-3.4 |
| EX-3.6 | The user tries to group or link while a run is going | Blocks it until the run ends | "A run is in progress. Try again when it finishes." | FR-3.13 |
| EX-3.7 | The user tries to group ISD documents in 2A | Refuses it | "Grouping isn't supported for this document type." | FR-3.1 |
| EX-3.8 | A linked set's IMS documents belong to different return periods | Sends each document's portal action for its own period | Each document shows its own result | FR-3.19 |
| EX-3.9 | The portal is still processing a push for one document in a set | Holds further actions on the set until the portal answers | The set shows "In progress" | FR-3.19 |
| EX-3.10 | Someone acts on one of the set's documents directly on the GST portal | The next IMS fetch updates that document's ITC Action. *To confirm* | The set shows that its documents now differ | FR-3.19 |
| EX-3.11 | A bulk file row names a document that isn't in Missing | Fails that row's group | "Document isn't in Missing" in the error file | FR-3.24 |
| EX-3.12 | A Group ID in the bulk file has rows on only one side | Creates the group without a link. *To confirm* | The results say the group was created but not linked | FR-3.24 |
| EX-3.13 | Two possible suggestions share a document | Shows only one of them | One suggestion | FR-3.25 |

### 10.4 Audit history (manual actions)

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-4.1 | Two users act on the same row at once | Refuses the second, and records the refused attempt | History shows both the change and the refused attempt | FR-4.10 |
| EX-4.2 | The user delinks a link made in an earlier run | Records the Delink; the Link entry stays | History shows both | FR-4.1 |
| EX-4.3 | Group, Link or Ungroup covers many documents | Writes an entry on every document in the set | Each document's history shows it | FR-4.3 |
| EX-4.4 | A reconciliation is deleted | Keeps its history, and brings it back if the reconciliation is restored. *To confirm* | After permanent deletion, admins can still export it | FR-4.13 |
| EX-4.5 | A document has a very long history | Loads it a page at a time | Newest first, with "Load more" | FR-4.4 |
| EX-4.6 | An IMS portal push times out | Records it as sent, and updates the entry when the portal answers | "Sent, awaiting portal", then the final result | FR-4.1 |
| EX-4.7 | The user doesn't have the download permission | Allows viewing, but not downloading | No Download button on history | FR-4.12 |

### 10.5 Return period shrinking

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-5.1 | A reconciliation was already shrunk before launch | Releases the leftover rows from removed months once, in a launch clean-up, and gives support a list of the reconciliations it changed. *To confirm* | Hidden leftovers are gone; visible numbers don't change | FR-5.2 |
| EX-5.2 | Two people edit the same reconciliation | Refuses the second save | "Changed by [user] at [time]. Reload to see the latest." | FR-5.1, FR-11.8 |
| EX-5.3 | The user removes a GSTIN from a multi-GSTIN reconciliation | Releases that GSTIN's records the same way as months. *To confirm* | The same confirmation, with that GSTIN's counts | FR-5.2 |
| EX-5.4 | The user changes the financial year | Blocks it, because that would release everything. *To confirm* | "Set up a new reconciliation for another financial year." | FR-5.2 |
| EX-5.5 | In IMS vs PR, a released document had an action sent to the portal | Leaves the portal as it is | The portal keeps the action; the reconciliation no longer shows the row | FR-5.2 |
| EX-5.6 | A released document's action was synced into another reconciliation | Leaves the other reconciliation as it is | No change there | FR-5.2 |
| EX-5.7 | A report was generated before the removal | Leaves that report as it was | New reports reflect the change | FR-5.2 |
| EX-5.8 | The removed month was the latest run month | After the re-run, Pending for this month follows the latest kept month | The filter names that month | FR-5.5, FR-6.3 |

### 10.6 Current month filter: Pending for this month

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-6.1 | A re-run in the same month | Rows already matched keep their month; new matches get this month | No change to earlier months | FR-6.5 |
| EX-6.2 | A delinked pair on a re-run | The run doesn't pair them again. *To confirm* | Both rows stay in Missing and show under the filter | FR-6.6 |
| EX-6.3 | An April purchase invoice finally matches a June GSTR-2B invoice | Stamps June, the month it was matched | It shows as matched in June | FR-6.5 |
| EX-6.4 | An IMS vs PR match with ITC Action "No action" | Hides it like Accept. *To confirm* | Hidden under the filter | FR-6.10 |

### 10.7 Filters, search and remembered choices

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-7.1 | Browser storage is cleared, or a private window is used | Uses the defaults | The default view, with no error | FR-7.9 |
| EX-7.2 | A remembered view points to a run that was deleted | Opens the latest run with defaults | The latest run | FR-7.4 |
| EX-7.3 | The user turned Pending for this month off, and then a new month is run | Turns the filter back on. *To confirm* | The filter is on for the new month | FR-7.10 |
| EX-7.4 | A pasted ID list is longer than the limit engineering sets | Takes the IDs up to the limit | A message says how many were taken, and asks the user to paste the rest separately | FR-7.18 |
| EX-7.5 | The user hides every column | Keeps a minimum set visible | The minimum columns stay | FR-7.16 |

### 10.8 IMS vs PR linking restriction

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-8.1 | The GSTIN has several 2B vs PR reconciliations | Searches all of them; if they disagree, uses the one with the latest action or run. *To confirm* | The tag names the reconciliation it came from | FR-8.1 |
| EX-8.2 | A multi-GSTIN IMS vs PR reconciliation | Looks up each GSTIN separately | Tags per GSTIN | FR-8.1 |
| EX-8.3 | Documents rejected in IMS during months that were never fetched | Can't detect them, because the GSTR-2B fetch doesn't store portal rejections | They stay in Missing, and help text explains why | FR-8.1 |
| EX-8.4 | Credit and debit notes | Looks them up by note number, note date and note type | Tagged like invoices | FR-8.1 |
| EX-8.5 | An amendment was matched in 2B | Looks up by the amended document | The purchase invoice matched to it is tagged | FR-8.1 |
| EX-8.6 | Import of goods | Looks up by bill of entry number, date and port code; otherwise doesn't tag | Tagged, or normal matching | FR-8.1 |
| EX-8.7 | A grouped set in 2B | Tags every purchase invoice in the set with the same reference | Unflag on one unflags the whole set | FR-8.2, FR-8.9 |
| EX-8.8 | The 2B match is undone after tagging | Re-checks tagged rows on each run, and changes or removes the tag. *To confirm* | The tag updates | FR-8.14 |
| EX-8.9 | The purchase invoice is edited or deleted after tagging | Re-checks it on the next run; a deleted invoice goes, with its tag | The tag updates or disappears | FR-8.3 |
| EX-8.10 | The lookup fails during the run | Carries on with the run, tags nothing, retries on the next run, and logs the error | The run completes as usual | FR-8.1 |
| EX-8.11 | An account has very many old invoices | Runs the lookup in batches by GSTIN and year | Progress shows on the run | FR-8.1 |
| EX-8.12 | A wrong pair already exists when a later lookup runs | Breaks the pair, sends the IMS record back to Missing, and tags the purchase invoice. *To confirm* | The pair disappears; the invoice shows its tag | FR-8.14 |
| EX-8.13 | The 2B row still has a 180-day reversal or ITC work pending | Tags it anyway; ITC is handled in 2B vs PR | Tagged as usual | FR-8.2 |

### 10.9 Live report status (Centrifugo)

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-9.1 | Several reports finish at once | Sends one notice per report | The bell shows how many are ready | FR-9.1 |
| EX-9.2 | A report is deleted in another tab | Removes its card on the next update | The card disappears | FR-9.1 |
| EX-9.3 | The Reports drawer is open in two tabs | Updates both | The same status in both tabs | FR-9.1 |

### 10.10 Landing page and result flow

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-10.1 | Someone else deletes a reconciliation the user is looking at | Removes the row from the list | The row disappears; an open result shows "This reconciliation isn't available" | FR-10.6 |
| EX-10.2 | A run completes with a warning, for example one side had no data | Opens Summary with the warning. *To confirm* | The warning at the top of Summary | FR-10.5 |
| EX-10.3 | GSTR-1 vs E-Way Bill, where neither side is a register | Labels the two sides GSTR-1 and E-Way Bill everywhere | Both sides named on Summary, Ledger and Documents | FR-10.9 |
| EX-10.4 | Where today's IMS vs PR screens live | Engineering to confirm. *To confirm* | The same landing page as the other recon types | FR-10.1 |
| EX-10.5 | Amounts that need rounding | Adds at full precision and rounds once, for display, to 2 decimals. *To confirm* | The same totals on every screen and file | FR-10.11 |
| EX-10.6 | Credit notes in Summary | Counts them as minus in amounts and as one document each | Net amounts | FR-10.10 |
| EX-10.7 | The user's last viewed reconciliation was deleted | Opens the organisation's most recent one instead | That reconciliation's results | FR-10.2 |
| EX-10.8 | The banner's content changes in a later release | Shows the new banner once, even to users who dismissed the old one. *To confirm* | The new banner | FR-10.24 |

### 10.11 Set-up page

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-11.1 | Only the GSTR period, or only the PR period, overlaps another reconciliation | Treats it as a clash on that side | The message says which side overlaps, and the months | FR-11.5 |
| EX-11.2 | The period is too long, or the end comes before the start | Stops the user before saving | The reason, and the limit | FR-11.3 |
| EX-11.3 | The GSTR-2B refresh before a run fails | Stops the run instead of using old data. *To confirm* | The failure, with Retry | FR-11.11 |
| EX-11.4 | One GSTIN in a run fails | Lets the others finish. *To confirm* | "Completed with a warning", and Retry for that GSTIN | FR-11.19 |
| EX-11.5 | The user deletes a reconciliation that others sync actions from | Lists those reconciliations on the confirm step | The list, before the OTP | FR-11.14 |
| EX-11.6 | A reconciliation is deleted in another tab while the user presses Run now | Refuses the run | "This reconciliation no longer exists", and the list refreshes | FR-11.10 |
| EX-11.7 | The IMS fetch is still running when the user saves the set-up | Saves the set-up, and makes the first run wait for the fetch. *To confirm* | "IMS data is still being fetched. The run will start when it finishes." | FR-11.22 |

### 10.12 Turn off Probable Match

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-12.1 | Probable is off in IMS vs PR | Makes no probable pairs; invoices tagged as settled in 2B aren't affected | Tagged invoices stay in Excluded | FR-12.3 |
| EX-12.2 | The setting changes while a report is being built | Builds the report from the run it came from | The report says which run it came from | FR-12.2 |
| EX-12.3 | Probable is off, and a debit-note pass is on | Runs the debit-note pass as usual; it's an exact pass | Debit-note matches as usual | FR-12.3, FR-2.1 |

### 10.13 Same invoice across financial years

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-13.1 | Two candidates fit, and one is in the same financial year | Pairs the same-year one normally; the other stays in Missing | The normal pair | FR-13.1 |
| EX-13.2 | The pair is found in IMS vs PR, and the purchase invoice is tagged as settled in 2B | Doesn't pair it | The invoice stays in Excluded | FR-13.6 |
| EX-13.3 | The user delinks a "Different financial year" pair | Sends both to Missing; the run doesn't pair them again. *To confirm* | Both in Missing | FR-13.2 |

### 10.14 IMS vs PR actions

| ID | Situation | What the system does | What the user sees | Linked to |
|---|---|---|---|---|
| EX-14.1 | The portal blocks a reduction for this note | Doesn't show the reduction fields, as in the IMS module | The IMS action only | FR-14.1 |
| EX-14.2 | The IMS bulk file uploaded from the reconciliation has rows for documents outside it | Handles them as the IMS module does | The same results as in the IMS module | FR-14.4 |
| EX-14.3 | The portal accepts the action but the reduction needs changing later | Lets the user edit the reduction and upload again, as in the IMS module | The updated value | FR-14.2 |

## 11. Non-functional requirements

| Area | Requirement |
|---|---|
| Performance | Bucket counts, lists, Summary, Ledger, Find Match and History open no slower than today's screens, and lists page on the server. Bulk actions on the largest selection finish without timing out. Engineering sets the targets. |
| Loading | While data loads, screens show placeholders, never zero counts, and Download stays off until the data arrives. |
| Consistency | Summary, buckets, Ledger, reports and GSTR-3B autofill read the same data for the same run and filters. |
| Reliability | One action updates the row, its bucket, the counts, the reports and its history together, or none of them. A retry or double click never repeats work. Every run, bulk job, sync and report ends in a clear state with a reason. |
| Concurrency | When two users act on the same row, the first change lands, and the second user sees that the row changed. |
| Security and access | The server checks permission and GSTIN access on every list, result, action, download and live subscription, not just on screen. |
| Privacy and compliance | Links, live messages, logs and analytics carry IDs only: never GSTINs, invoice numbers, supplier names or emails. Error logs stop storing user emails and organisation names. This follows the DPDP Act 2023, and history retention follows GST record keeping (CGST Act, Section 36). |
| Audit | Every manual change is recorded with who, when, and before and after (§8.4). |
| Existing data | At launch, existing rows move from today's status codes to buckets, Match Type and ITC Action without losing data. Downloads, email reports and API users keep working, or get a migration path. |
| Accessibility | Buckets, Match Type, ITC Action and differences never rely on colour alone. Screens work by keyboard, with visible focus and screen-reader labels. |
| Wording | Every label follows the Nomenclature Dictionary word for word. Errors are plain, and give a next step; raw server errors never reach the screen. |
| Links | Every result view has a stable link. Reload, back and forward keep the user's place, and old links redirect. |
| Scale | A reconciliation with many GSTINs, long periods and a long history behaves like a small one: the same views, filters and steps. |
| Time | Dates and times show in IST. |

## 12. Analytics and tracking

Event names follow area_object_action. Properties carry IDs only.

| Event | Fires when | Properties | Question it answers |
|---|---|---|---|
| `reco_bucket_viewed` | The user opens a bucket | recon_id, run_id, bucket, sub_type | Which buckets do people work in? |
| `reco_filter_applied` | The user applies or clears a filter | recon_id, filter_name, bucket | Which filters matter? |
| `reco_bucket_downloaded` | The user downloads a bucket report | recon_id, bucket, row_count, pending_filter_on | Which reports are used, and is the current-month file one of them? |
| `reco_action_taken` | An action completes | recon_id, action, row_count, bucket, source (row or bulk), set_kind (single, one-to-many or many-to-many), pair_kind (standard, debit note or different year) | Which actions do people take, and where? Are group, debit-note and cross-year links used? |
| `reco_action_reverted` | The user reverts | recon_id, action_undone | How often are actions undone? |
| `reco_action_failed` | An action fails | recon_id, action, error_code | Where do actions fail? |
| `reco_find_match_opened` | The user opens Find Match | recon_id, on_group | Is linking used, including on groups? |
| `reco_pending_filter_changed` | The filter is shown on by default, or turned on or off | recon_id, state, run_month | Do people use this month's view? |
| `reco_history_opened` | The user opens a row's History, or the reconciliation's | recon_id, scope (row or reconciliation) | Is history used? |
| `reco_history_downloaded` | The user downloads history | recon_id, scope | Do users need history exports? |
| `reco_setup_saved` | A set-up is created or edited | recon_id, change_type, dn_matching_on, probable_off | How often are set-ups changed, and with which options? |
| `reco_setup_clash` | A clash message shows | recon_type, side | How often do set-ups clash? |
| `reco_run_requested`, `reco_run_finished` | A run is requested, or ends | recon_id, run_id, state | How often do runs fail? |
| `reco_run_cancelled` | An admin cancels or resets a run | recon_id, run_id | How often do runs get stuck? |
| `reco_schedule_skipped` | A scheduled slot is skipped | recon_id, reason_code | Why do schedules miss? |
| `reco_delete_requested`, `reco_restored` | A delete is requested, or a reconciliation is restored | recon_id | Are deletes reversed often? |
| `reco_report_finished` | A report ends | recon_id, report_type, state | Do reports fail or come back empty? |
| `reco_report_retried` (new) | The user retries a failed report | recon_id, report_type | How often do reports need a retry? |
| `reco_live_disconnected` | The live connection drops | recon_id, screen | How reliable are live updates? |
| `reco_view_results_opened` (new) | View Results opens | recon_id, run_id, source (last viewed, organisation default or row) | Do people land where they left off? |
| `reco_summary_view_clicked` (new) | The user clicks View on a Summary row | recon_id, bucket, sub_type | Which Summary rows lead to work? |
| `reco_period_removed` (new) | Months are removed and their records released | recon_id, side, months_removed, released_count | How often do users shrink reconciliations? |
| `reco_dn_matching_changed` (new) | The debit-note card is turned on or off, or its ticks change | recon_id, state, fields_ticked (field names only) | Who uses debit-note matching, and with which fields? |
| `reco_probable_toggle_changed` (new) | Turn off Probable Match is ticked or unticked | recon_id, recon_type, state | Who turns probable matching off? |
| `reco_ims_settled_tagged` (new) | The first IMS vs PR run tags invoices | recon_id, matched_count, accepted_count, rejected_count | How many old invoices were already settled in 2B? |
| `reco_ims_unflagged` (new) | The user unflags tagged invoices | recon_id, row_count | Are tags often wrong? |
| `reco_bulk_id_search` (new) | The user runs a bulk search by pasted IDs | recon_id, id_count, found_count | Is bulk search used, and do lists match? |
| `reco_table_settings_changed` (new) | Columns are reordered, frozen, shown or hidden | screen, change_type | How do people arrange their tables? |
| `reco_filters_restored` (new) | A list opens with remembered filters | screen | Is remembering used? |
| `reco_filters_cleared` (new) | The user clicks Clear filters | screen | Do remembered filters get in the way? |
| `reco_intro_banner_dismissed` (new) | The user dismisses the intro banner | recon_type | Do people read the banner? |
| `reco_select_all_pages` (new) | The user selects all rows across pages | recon_id, bucket, row_count | How big are bulk actions? |
| `reco_group_suggestion_actioned` (new) | The user accepts or dismisses a suggested group | recon_id, action | Are suggestions useful? |
| `reco_bulk_group_uploaded` (new) | A bulk group-and-link file finishes | recon_id, groups_count, failed_count | Is bulk grouping used, and how often does it fail? |
| `reco_ims_fetch_during_setup` (new) | The IMS fetch during set-up ends | recon_id, state | How often does the fetch fail? |
| `reco_ims_cn_reduction_saved` (new) | A credit or debit note's ITC reduction is saved | recon_id, source (row or bulk) | Do users set reductions from the reconciliation? |
| `reco_ims_upload_status` (new) | An upload that spans pages ends | recon_id, row_count, failed_count, state | How often do large uploads fail? |

## 13. Release plan

**Phases**

| Phase | Who gets it | Target date | Go-ahead when |
|---|---|---|---|
| 1. Internal | QA and product, on pre-production | [ ] | Every Must acceptance criterion passes, and the launch clean-up and back-fill are tested on anonymised copies of real reconciliations |
| 2. Pilot | [Selected clients] | [ ] | No blocking issues for an agreed period, and support is briefed |
| 3. General availability | All clients | [ ] | Help docs are live, and the Metabase dashboards are live |

**Where the tickets stand (29 Sep 2026)**
- **Delivered, kept as they are:** AUT-7343, AUT-8661, AUT-8717, AUT-9207.
- **In development:** AUT-8044, AUT-8307, AUT-9498, AUT-9862, AUT-9912, AUT-10486, AUT-10663.
- **Ready for development:** AUT-7558, AUT-8637, AUT-9499, AUT-9664, AUT-9773, AUT-9866, and AUT-9927 (outside the epic). AUT-10345 is ready for pre-production.
- **Not started:** AUT-8943, AUT-9876, AUT-10346, AUT-10362, AUT-10494.
- **On hold:** AUT-9349, AUT-9767, AUT-10473.

**Order of work**
1. **Tasks 1, 4 and 10 go together:** the bucket model, history and the result flow. Revert reads history, and Summary and Documents share the four buckets.
2. **Task 9 ships with the reports:** in phase 1, only report status is live, and Refresh stays as the fallback.
3. **Tasks 6 and 12 can ship on their own:** both are already in development.
4. **Task 11 hosts two settings:** the debit-note card (task 2) and Turn off Probable Match (task 12). If task 11 slips, both go into today's set-up drawer.
5. **Task 5 needs the edit flow:** it ships with task 11, or on today's edit.
6. **Tasks 2 and 3 build on Link** from task 1. IMS vs PR group linking needs the per-document portal calls.
7. **Task 13 changes matching:** it ships after the tax review, with task 1.
8. **Task 8 needs 2B vs PR data:** it runs on each GSTIN's first IMS vs PR run after release.
9. **Task 7 ships with task 1's screens.** AUT-9767 is on hold.
10. **Task 14 ships with the IMS vs PR screens.** It reuses the IMS module's rules and bulk file.
11. **Sales and 6A/8A recons move with tasks 1, 10 and 11.** They share the same pages, with the recon-specific differences in §7.

**Launch details**
- **Feature switch:** per client, for the whole revamp during the pilot. Debit-note matching and Turn off Probable Match stay off by default after that too.
- **Existing data:**
  - Map today's status codes to buckets, Match Type and ITC Action.
  - Back-fill "Matched in" (FR-6.9).
  - Write one "Before this release" history entry per row (FR-4.14).
  - Keep existing combined sets as groups (FR-3.17).
  - Release leftover rows from months removed before launch (EX-5.1).
  - Drop saved filters that point to old buckets (FR-7.8).
- **Rollback:** switch the client back. Until general availability, today's status codes keep being written alongside the new fields, so the old screens stay correct. *To confirm*
- **Dependencies:**
  - Backend: live updates and APIs
  - Run engine: debit-note pass, probable switch, cross-year pairing, suggested groups, IMS lookup, release and back-fill
  - IMS module: credit-note ITC reduction rules and the bulk file
  - Frontend
  - GST portal: IMS actions
  - Design
  - Data: Metabase dashboards
  - Support: help docs and briefing
- **Ready to launch:**
  - help docs for the new pages, the four buckets and new labels, the debit-note card, Turn off Probable Match, Pending for this month, removing months, suggested groups and bulk grouping, the IMS tags, and credit-note ITC reduction
  - an updated match status guide
  - release notes with a sample of the new reports
  - a support briefing
  - events visible in Metabase

**Risks**

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| The default ITC Action on system matches isn't decided | Medium | High | Decide before build (§14, question 1) |
| Tickets describe different rules from this PRD (AUT-9349, AUT-9664, AUT-10494, AUT-9773, AUT-9866) | High | Medium | Settle the §14 questions, then update those tickets |
| Removing months releases data that users meant to keep | Medium | High | Show the counts and ask for confirmation; suggest Pending for this month instead |
| The new report shape breaks clients' own templates or ERP imports | Medium | High | Share a sample file before launch, and keep the old consolidated report for a transition period. *To confirm* |
| The cross-year pairing gets a real case wrong | Medium | Medium | Pairs go to Mismatch, never auto-accepted, and the tax reviewer signs off |
| Turning off Probable Match changes what GSTR-3B autofill counts | Medium | Medium | Tax team to confirm (§14) |
| The back-fill can't date some rows | Medium | Medium | Those rows stay visible, never hidden, and the back-fill logs them |
| The supplier name check blocks good debit-note matches | Medium | Medium | Compare ignoring case, spaces and punctuation, and leave it unticked by default |
| The IMS lookup is heavy on large accounts | Medium | Medium | Batch by GSTIN and year, show progress on the run, and retry on the next run if it fails |

## 14. Open questions and decisions

**Open**

| # | Question | Recommended default | Owner | Status | Date |
|---|---|---|---|---|---|
| 1 | What ITC Action does a system match start with? | Accept, so matched credit is claimable by default | Product, tax | To confirm | |
| 2 | Which mismatch sub-type wins when several fields differ? | Tax, then Invoice no., then Date, with every reason listed on the row | Product | To confirm | |
| 3 | Bucket report: one merged sheet with a row per document (this PRD, later direction), or one sheet per invoice type (AUT-9349, on hold)? | One merged sheet; update AUT-9349 | Product, engineering | To confirm | |
| 4 | Do 2A reports get ITC Status and ITC Action columns? | No, because 2A credit follows 2B | Product | To confirm | |
| 5 | AUT-10494 defines ITC Status as claim stages (Claimed, Reversal, 180-day reversal, Reject, Re-claimed). The 23 Sep final logic keeps ITC Status = Eligible, Ineligible or Partial Eligible, and ITC Action = Accept, Reject or Pending. Which is right? | The final logic; update AUT-10494 | Product | To confirm | |
| 6 | Is Revert locked once the invoice's GSTR-3B is filed? | Yes | Product, tax | To confirm | |
| 7 | Does the debit-note card need at least one amount, plus the date or the number? | Yes | Product | To confirm | |
| 8 | How is supplier name compared on the card? | Ignoring case, spaces and punctuation; unticked by default | Product | To confirm | |
| 9 | AUT-9664 asks for manual B2B ↔ debit note linking only, with no automatic search. This PRD adds the automatic pass behind a setting. Keep both? | Yes; update AUT-9664 or add a ticket for the automatic pass | Product | To confirm | |
| 10 | Your scope matrix marks 2A for B2B ↔ debit note force match and auto-link, but not for the toggle. Does 2A get the automatic pass? | No: manual linking in 2A (FR-2.15), and the automatic pass in 2B and IMS behind the toggle | Product | To confirm | |
| 11 | Are cross-GSTIN links tagged? | Yes, like probable matches | Product | To confirm | |
| 12 | Do group saves get all-or-nothing, lock-first and this-reconciliation-only checks, with ITC eligibility from GSTR-2B? | Yes | Engineering | To confirm | |
| 13 | In IMS vs PR, when one document in a set can't take a portal action, is the whole set refused? | Yes | Product | To confirm | |
| 14 | How long is history kept, and does each existing row get a "Before this release" entry? | The GST record-keeping period; yes | Product, tax | To confirm | |
| 15 | Are system events recorded in history in this phase? | No, next phase | Product | To confirm | |
| 16 | Return period shrinking: handle removal (AUT-8943, this PRD), or block it (AUT-9118)? | Handle it; close AUT-9118. If the block is chosen instead, it ships with or after Pending for this month (decided 25 Sep). | Product | To confirm | |
| 17 | After months are removed, does the re-run start by itself? | Yes | Product | To confirm | |
| 18 | Removing a GSTIN releases its records the same way, and changing the financial year is blocked? | Yes to both | Product | To confirm | |
| 19 | Is "Matched in" back-filled at launch and shown as a column? | Yes to both | Product | To confirm | |
| 20 | Are IMS "No action" rows hidden like Accept under Pending for this month? | Yes | Product | To confirm | |
| 21 | Do remembered filters follow the user across devices? And are column settings saved per user, or kept for the session (AUT-9767)? | This browser only for now; saved per user | Product, engineering | To confirm | |
| 22 | Does the Pending for this month choice reset when a new month is run? | Yes | Product | To confirm | |
| 23 | Distinct-ID bulk search (AUT-10345): which recon comes first? The title says 2B vs PR, the description says IMS vs PR. | Follow the description: IMS vs PR first | Product | To confirm | |
| 24 | Summary layout: two side-by-side cards (AUT-9773), or one comparative table (PRD 4 and the epic)? | One table, with the GSTR and PR sides next to each other | Product, design | To confirm | |
| 25 | IMS tagging: does a real IMS record win? Does the lookup run once when a 2B vs PR reconciliation appears later? Are purchase-only accepts tagged? | Yes; yes; no | Product | To confirm | |
| 26 | Cross-year pairs (AUT-10362): do they go to Mismatch as "Different financial year" when everything else matches? | Yes, never auto-accepted | Product, tax | To confirm | |
| 27 | Your task list says to stop linking across financial years in IMS vs PR. AUT-10362 asks to relax the year block, and AUT-9499 keeps old invoices out through the 2B lookup. So is the manual Link across years left unblocked? | Yes, no new block | Product | To confirm | |
| 28 | With Probable off, can GSTR-3B autofill count those invoices from Missing? | Tax team to confirm; until then, show a note on autofill when Probable is off | Tax | To confirm | |
| 29 | Where do the debit-note card and Turn off Probable Match live if the new set-up page isn't in this release? | The matching section of today's set-up drawer | Product, design | To confirm | |
| 30 | Is the old consolidated report kept for a transition period? | Yes | Product | To confirm | |
| 31 | Suggested groups: which documents qualify, how close must the net amount be, and how many notes can one suggestion hold? | One invoice plus the same supplier's notes, net equal within the reconciliation's tolerance, with a limit engineering sets (see A4) | Product, engineering | To confirm | |
| 32 | A Group ID in the bulk file with rows on only one side: create the group without a link, or fail it? | Create the group, don't link it, and say so | Product | To confirm | |
| 33 | Credit-note ITC reduction: Yes/No and Remarks only (AUT-9927), or also the declared tax amounts (scope workbook)? | Mirror the IMS module exactly | Product | To confirm | |
| 34 | What does the Upload toggle on the IMS vs PR floating bar do when it's off? | Saves the action without uploading, marked "Not uploaded", as on the other screens | Product, design | To confirm | |

**Needs analysis before it's built**

| # | Item | What to decide | Owner | Feeds |
|---|---|---|---|---|
| A1 | Probable match criteria | Which probable-match criteria can be shown to users as settings | Product, domain experts | Tasks 11 and 12 |
| A2 | Invoice number and date mismatch settings | Which invoice-number and date mismatch settings can be shown to users | Product, domain experts | Task 11 |
| A3 | Priority between invoice number and date mismatches | Analyse data to set the priority logic | Product, domain experts, data | Task 1 (question 2) |
| A4 | One-to-many linking | Analyse data before the automatic logic is finalised | Product, domain experts, data | Suggested groups (FR-3.23) and phase 2 auto-linking |

**Decided**

| # | Decision | Date |
|---|---|---|
| D1 | Four buckets plus the Excluded drawer. Reject sends a row to Excluded; Mark Pending never moves a row. | 24 Sep 2026 |
| D2 | Revert undoes the last Accept, Reject, Mark Pending or Link, until the next run. Delink, Group and Ungroup can't be reverted. | 24 Sep 2026 |
| D3 | Pending for this month is a global filter, on by default once the reconciliation has run in two months. "This month" is the latest run month. | 25 Sep 2026 |
| D4 | The debit-note card rows: Supplier GSTIN, Buyer GSTIN and Reverse charge (2B only) are locked. Supplier name, number, date, tax and taxable value are picked by the user, with ₹ buffers defaulting to 0. | 25 Sep 2026 |
| D5 | Group linking covers 2B vs PR, 2A vs PR and IMS vs PR. There's no amount check, and GSTINs may differ across a link. (IMS vs PR added on 29 Sep.) | 25 and 29 Sep 2026 |
| D6 | IMS vs PR first run: purchase invoices three or more months old are looked up in 2B vs PR. Matched, Accepted and Rejected ones are marked Removed, sit in Excluded, and are kept out of linking and portal actions; Unflag undoes it. | 28 Sep 2026 (AUT-9499) |
| D7 | Backend builds live updates (Centrifugo). In phase 1 they carry report status only; live status of recon execution, bulk jobs, action sync and other users' changes is phase 2. | 29 Sep 2026 |
| D8 | A pair within tolerance is a Rule match; Exact means every compared field agrees. | AUT-10486 |
| D9 | Turn off Probable Match is unticked by default, covers every recon type, and applies from the next run. | AUT-10663 |
| D10 | The landing page, result flow, set-up page and Turn off Probable Match are in this PRD. | 29 Sep 2026 |
| D11 | Phase 1 covers all eight recon types, 6A, 8A and sales recons included, per the scope matrix. | 29 Sep 2026 |
| D12 | Phase 2: automatic cross-type grouping and linking, automatic one-to-many linking, ITC at risk, the ITC % column, and Review and Prepare Table 4. | 29 Sep 2026 |
| D13 | Linking IMS invoices to invoices already matched in 2B is handled by AUT-9499 (task 8). | 29 Sep 2026 |
| D14 | Suggested groups and grouping by bulk upload are in phase 1. | 29 Sep 2026 |
| D15 | Matching logic and where each action sends an invoice don't change; an action lands the invoice in the new bucket that holds its old destination. Sales recons keep today's button labels. | 29 Sep 2026 |

## 15. Glossary

| Term | Plain meaning |
|---|---|
| Reconciliation | Comparing the invoices in the business's purchase register with what suppliers filed on the GST portal |
| Purchase register (PR) | The business's own record of purchase invoices, usually exported from its accounting system |
| GSTR-2B | The monthly statement from the GST portal listing the invoices suppliers filed for the business, used to claim credit |
| GSTR-2A | A running view of what suppliers have filed for the business |
| IMS | The Invoice Management System on the GST portal, where the business accepts, rejects or keeps pending each supplier invoice |
| GSTR-3B | The monthly return where the business reports its tax and claims credit |
| ITC | Input tax credit: the GST a business paid on purchases and can claim back |
| Return period | The month a document belongs to in a return |
| Financial year | India's tax year, from April to March |
| Configuration / View Results | The two tabs of the recon page: the list of reconciliations, and one reconciliation's results |
| Summary / Ledger / Documents | Results by bucket, by supplier, and invoice by invoice |
| Bucket | A group of invoices with the same result: All, Matched, Mismatch or Missing |
| Excluded | A drawer for invoices kept out of the reconciliation, such as ones the user rejected or ones replaced by an amendment |
| Match Type | How a pair came to be matched: Exact match (everything agrees), Rule match (a rule or tolerance allowed a small gap), Accepted (the user accepted it) or Forced match (the user linked it) |
| ITC Action | The user's decision on credit: Accept, Reject or Pending (IMS vs PR adds No action) |
| ITC Status | Whether credit is available, worked out from the data: Eligible, Ineligible or Partial Eligible |
| Probable match | A likely pair where something differs, such as a similar invoice number |
| Link / Delink | Joining two invoices by hand into a match, or undoing a match |
| Group / Ungroup | Treating an invoice and its notes as one row, or splitting them again |
| Revert | Undoing the last action on a row |
| Run / re-run | The system matching the reconciliation's data, for the first time or again |
| Run month | The latest month a reconciliation has been run for |
| Pending for this month | The filter that shows only what still needs work in the run month |
| Matched in | The month a pair was matched |
| Release (a month) | Taking a month's records out of a reconciliation cleanly, so nothing is left behind |
| Distinct ID | A unique ID for each document, used to find a pasted list of documents |
| Recon types | The eight comparisons in scope: GSTR-2B, GSTR-2A, IMS, GSTR-6A and GSTR-8A against the purchase register; GSTR-1 and e-invoices against the sales register; and GSTR-1 against e-way bills |
| Sales register | The business's own record of sales invoices |
| GSTR-1 | The monthly return in which a business reports its sales |
| E-invoice / e-way bill | An invoice registered on the government's e-invoice system / the document needed to move goods |
| Suggested group | An invoice and notes the system thinks belong together; nothing happens until the user confirms |
| ITC reduction (credit note) | The tax credit a buyer gives back because of a supplier's credit note, declared in IMS |
| Credit note / debit note | A supplier's document that lowers or raises the amount of an earlier invoice |
| Amendment | A supplier's corrected version of a document already filed |
| Reverse charge | When the buyer, not the supplier, pays the GST |
| Place of supply | The state where the supply is treated as made |
| Tolerance / buffer | The small difference in rupees allowed when comparing amounts |
| Action sync | Copying actions from one reconciliation into another, for example from 2B vs PR to 2A vs PR |
| Bulk job | An action or upload applied to many rows at once |
| Live updates (Centrifugo) | The service that pushes changes to open screens without a reload. In phase 1, it carries report status only |

## 16. Sign-off and change log

| Role | Name | Decision | Date |
|---|---|---|---|
| Product | Siddharth Bhardwaj | | |
| Engineering | [ ] | Approved / Changes needed | |
| Design | [ ] | | |
| QA | [ ] | | |
| Domain / tax | [ ] | | |

| Version | Date | Author | What changed |
|---|---|---|---|
| v0.1 | 29 Sep 2026 | Siddharth Bhardwaj | First draft: nine tasks in the PRD standard |
| v0.4 | 29 Sep 2026 | Siddharth Bhardwaj | Live updates cover report status only in phase 1; the rest moved to phase 2. Sales recons keep today's button labels. Added the rule that matching and where each action sends an invoice don't change, with a table of where today's buckets go. |
| v0.3 | 29 Sep 2026 | Siddharth Bhardwaj | All eight recon types in scope. Added IMS vs PR actions (task 14, AUT-9927), suggested groups and grouping by bulk upload, select all across pages, the intro banner and the IMS fetch during set-up. Phase 2 list and analysis items added. Linking to already-matched IMS invoices is handled by task 8. Cross-year matching now covers 2A too. |
| v0.2 | 29 Sep 2026 | Siddharth Bhardwaj | Scope aligned to epic AUT-8133 and its child tickets. Added the landing page and result flow, the set-up page, Turn off Probable Match, IMS vs PR group linking, and same invoice across financial years. Return period shrinking now releases months (AUT-8943). Added tickets folded into existing tasks. |
