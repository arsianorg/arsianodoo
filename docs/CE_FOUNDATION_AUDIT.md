# Odoo 20.0 CE Foundation Audit (`T-009-AUDIT`)

Read-only audit against local `./odoo/addons/` and `./odoo/odoo/addons/` (no code, DB, or Git commits modified).

## 1. The 19 Enterprise-Locked Apps (`docs/APPS_AUDIT.md` Table 1)

`accountant, web_mobile, web_studio, hr_appraisal, helpdesk, appointment, social, marketing_automation, knowledge, sale_amazon, voip, sale_subscription, planning, timesheet_grid, sign, stock_barcode, mrp_workorder, mrp_plm, quality_control`

## 2. Verified CE Foundations in `./odoo/addons/`

- **Accounting (`account`, `analytic`, `l10n_in_edi`, `account_edi`, `spreadsheet_account`, `stock_account`, `mrp_account`):**
  - Groups: `group_account_readonly`, `group_account_invoice`, `group_account_basic`, `group_account_user`, `group_account_manager`, `group_account_secured`.
  - Models: `account.bank.statement`, `account.journal`, `account.move`, `account.payment`, `account.reconcile.model`, `account.report`, `account.tax`, `account.fiscal.position`, `account.analytic.account`.
  - Menus: `menu_finance_entries` (Journal Entries, Analytic Items), `menu_action_account_moves_all`, `menu_action_analytic_reporting`, `account_reports_legal_statements_menu`.
  - Reports present: `account_invoice_report.py`, `account_stock_valuation_report.py`, `account_hash_integrity_templates.py` (plus `spreadsheet_dashboard_account` / `sale` / `stock_account`).
- **Attachments / Documents:** `ir.attachment`, `mail` (`mail.thread` + `mail_thread_main_attachment.py`), `spreadsheet`, `html_editor`.
- **Signatures / Portal:** `portal`, `sale/controllers/portal.py`, `web` `NameAndSignature` (`signature_pad.umd.js`) and `signature_field.js`, `sale_pdf_quote_builder`.
- **Views & Automation:** `list`, `form`, `graph`, `pivot`, `calendar`, `kanban`, `activity` (`ir.ui.view`), `web_hierarchy`, `base_automation`.

## 3. Mapping All 19 Locked Apps: Exists in CE vs. Genuinely Missing

| # | Locked App (`tech_name`) | Exists in `./odoo/addons/` (CE Foundation) | Genuinely Missing (Enterprise-Only) |
| ---: | --- | --- | --- |
| 1 | Accounting (`accountant`) | `account`, `analytic`, `group_account_readonly`/`user`/`manager`, `account.bank.statement`, `account.reconcile.model`, journal entries, `account.report`, `l10n_in_edi`, `spreadsheet_dashboard_account` | Dynamic P&L/Balance Sheet/Cash Flow UI, bank sync & full reconciliation widget, assets/depreciation, deferred revenue, budgets UI, audit/lock-date wizard suite |
| 2 | Android & iPhone (`web_mobile`) | Responsive `web` PWA/mobile views, mobile kanban cards | Native iOS/Android shell wrapper, push notifications, native contacts/camera bridge |
| 3 | Studio (`web_studio`) | Custom addons via `office_custom_suite`, `base_automation`, `ir.ui.view`, `ir.access` | No-code drag-and-drop view/field/report/app builder UI |
| 4 | Appraisal (`hr_appraisal`) | `hr`, `hr_skills`, `survey`, `mail` activities, `calendar` | Dedicated appraisal cycles, 360° feedback workflow, goal/review tracking UI |
| 5 | Helpdesk (`helpdesk`) | `project` (stages/kanban/portal), `mail` email aliases/chatter, `im_livechat`, `website` | Dedicated ticket model, SLA timers/policies, helpdesk ratings & team routing UI |
| 6 | Appointments (`appointment`) | `calendar`, `website`, `mail`, `portal` | Public self-service booking slots, resource/host availability engine |
| 7 | Social Marketing (`social`) | `mass_mailing`, `mass_mailing_sms`, `website`, `utm`/links | Native Facebook/LinkedIn/X/Instagram posting, feeds & social analytics |
| 8 | Marketing Automation (`marketing_automation`) | `mass_mailing`, `mass_mailing_sms`, `base_automation`, `crm` | Visual multi-step campaign builder with timed drip branches & A/B stats |
| 9 | Knowledge (`knowledge`) | `html_editor`, `mail` chatter, `ir.attachment`, `project_todo`, `spreadsheet` | Collaborative wiki/article tree, slash commands, embedded live view blocks, favorites |
| 10 | Amazon Connector (`sale_amazon`) | `sale_management`, `stock`, `account`, REST/cron via custom Python | Official Amazon SP-API order/FBA/inventory sync connector |
| 11 | Phone (`voip`) | `phone_validation`, `sms`, `crm` logging, `mail` activities | Built-in WebRTC SIP dialer, call queue widget, call recording integration |
| 12 | Subscriptions (`sale_subscription`) | `sale_management`, `account`, `portal`, `ir.cron`, `sale_pdf_quote_builder` | Recurring billing engine, MRR/churn KPIs, subscription templates & dunning |
| 13 | Planning (`planning`) | `calendar` (resource/date views), `hr`, `project`, `sale_project` | Drag-and-drop shift Gantt, open shifts, role planning templates & publishing |
| 14 | Timesheets (`timesheet_grid`) | `hr_timesheet`, `sale_timesheet`, `project` | Editable weekly grid view widget, timer bar, Timesheet-to-SO grid UX |
| 15 | Sign (`sign`) | `web` `NameAndSignature` / `signature_field.js`, `portal`, `ir.attachment`, `mail` | PDF field placement designer, multi-signer routing, cryptographic tamper audit trail |
| 16 | Barcode (`stock_barcode`) | `barcodes`, `barcodes_gs1_nomenclature`, `stock`, `purchase_stock` | Handheld full-screen barcode picking/putaway/inventory UI & step scanner |
| 17 | MRP II (`mrp_workorder`) | `mrp`, `mrp_account`, `stock` (BoMs, Kits, MOs, Work Centers) | Tablet shop-floor work order UI, real-time work center control panel, Gantt scheduling |
| 18 | PLM (`mrp_plm`) | `mrp` BoMs, `product`, `mail` chatter, `ir.attachment` | ECO (Engineering Change Orders), BoM versioning approvals & revision diff UI |
| 19 | Quality (`quality_control`) | `stock`, `mrp`, `base_automation`, `mail` activities, `ir.attachment` | Quality control points/checks/alerts models, pass-fail gates on pickings/MOs |
