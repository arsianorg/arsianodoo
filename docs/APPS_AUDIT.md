# Odoo 20.0 Apps Audit (`odoo_dev`)

Snapshot queried from `ir_module_module` (`application = true`, ordered by category and app name) on `odoo_dev`.

## Summary Counts

| Category | Count |
| --- | ---: |
| **Enterprise-Locked Apps** (`to_buy = true`) | 19 |
| **Free Community Apps Not Yet Installed** (`to_buy = false` and `state != 'installed'`) | 17 |
| **Currently Installed Apps** (`state = 'installed'`) | 18 |
| **Total Listed Applications** (`application = true`) | 54 |

## 1. Enterprise-Locked Apps (Requires Upgrade / Cannot Run Locally)

| App Name | Technical Name | Category | State |
| --- | --- | --- | --- |
| Accounting | `accountant` | Accounting / Invoicing | `uninstallable` |
| Android & iPhone | `web_mobile` | Administration / Administration | `uninstallable` |
| Studio | `web_studio` | Administration / Administration | `uninstallable` |
| Appraisal | `hr_appraisal` | Appraisals | `uninstallable` |
| Helpdesk | `helpdesk` | Helpdesk | `uninstallable` |
| Appointments | `appointment` | Marketing | `uninstallable` |
| Social Marketing | `social` | Marketing | `uninstallable` |
| Marketing Automation | `marketing_automation` | Marketing / Email Marketing | `uninstallable` |
| Knowledge | `knowledge` | Productivity | `uninstallable` |
| Amazon Connector | `sale_amazon` | Sales / Sales | `uninstallable` |
| Phone | `voip` | Sales / Sales | `uninstallable` |
| Subscriptions | `sale_subscription` | Sales / Sales | `uninstallable` |
| Planning | `planning` | Services / Project | `uninstallable` |
| Timesheets | `timesheet_grid` | Services / Timesheets | `uninstallable` |
| Sign | `sign` | Sign | `uninstallable` |
| Barcode | `stock_barcode` | Supply Chain | `uninstallable` |
| MRP II | `mrp_workorder` | Supply Chain | `uninstallable` |
| Product Lifecycle Management (PLM) | `mrp_plm` | Supply Chain | `uninstallable` |
| Quality | `quality_control` | Supply Chain | `uninstallable` |

## 2. Free Community Apps Not Yet Installed (Installable Locally)

| App Name | Technical Name | Category | State |
| --- | --- | --- | --- |
| Expenses | `hr_expense` | Human Resources / Expenses | `uninstalled` |
| Fleet | `fleet` | Human Resources / Fleet | `uninstalled` |
| Lunch | `lunch` | Human Resources / Lunch | `uninstalled` |
| Recruitment | `hr_recruitment` | Human Resources / Recruitment | `uninstalled` |
| Time Off | `hr_holidays` | Human Resources / Time Off | `uninstalled` |
| Events | `website_event` | Marketing / Events | `uninstalled` |
| Marketing Card | `marketing_card` | Marketing / Marketing Card | `uninstalled` |
| Surveys | `survey` | Marketing / Surveys | `uninstalled` |
| Point of Sale | `point_of_sale` | Sales / Point of Sale | `uninstalled` |
| Restaurant | `pos_restaurant` | Sales / Point of Sale | `uninstalled` |
| Repairs | `repair` | Supply Chain / Inventory | `uninstalled` |
| Maintenance | `maintenance` | Supply Chain / Maintenance | `uninstalled` |
| Live Chat | `im_livechat` | Website / Live Chat | `uninstalled` |
| Online Jobs | `website_hr_recruitment` | Website / Website | `uninstalled` |
| Website | `website` | Website / Website | `uninstalled` |
| eCommerce | `website_sale` | Website / Website | `uninstalled` |
| eLearning | `website_slides` | Website / eLearning | `uninstalled` |

## 3. Currently Installed Apps

| App Name | Technical Name | Category | State |
| --- | --- | --- | --- |
| Invoicing | `account` | Accounting / Invoicing | `installed` |
| Office Custom Suite | `office_custom_suite` | Customizations | `installed` |
| Attendances | `hr_attendance` | Human Resources / Attendances | `installed` |
| Employees | `hr` | Human Resources / Employees | `installed` |
| Skills Management | `hr_skills` | Human Resources / Employees | `installed` |
| Email Marketing | `mass_mailing` | Marketing / Email Marketing | `installed` |
| SMS Marketing | `mass_mailing_sms` | Marketing / Email Marketing | `installed` |
| Calendar | `calendar` | Productivity / Calendar | `installed` |
| Data Recycle | `data_recycle` | Productivity / Data Cleaning | `installed` |
| Discuss | `mail` | Productivity / Discuss | `installed` |
| To-Do | `project_todo` | Productivity / To-Do | `installed` |
| CRM | `crm` | Sales / CRM | `installed` |
| Contacts | `contacts` | Sales / CRM | `installed` |
| Sales | `sale_management` | Sales / Sales | `installed` |
| Project | `project` | Services / Project | `installed` |
| Inventory | `stock` | Supply Chain / Inventory | `installed` |
| Manufacturing | `mrp` | Supply Chain / Manufacturing | `installed` |
| Purchase | `purchase` | Supply Chain / Purchase | `installed` |
