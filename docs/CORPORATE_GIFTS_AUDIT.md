# `corporate_gifts` (20.0.1.7) Compatibility Audit

Status: **BLOCKED** — Both extracted modules carry `'license': 'OEEL-1'` (Odoo Enterprise) and depend on Enterprise-only modules that are absent from the official `odoo:20.0` Community image. **Nothing was installed, committed, or pushed.**

Archive inspected: `corporate_gifts-20.0.1.7.zip` (gitignored via `*.zip`)
Extracted cleanly into:
- `addons/corporate_gifts/` (`version: 1.7`, `license: OEEL-1`, `application: True`)
- `addons/base_industry_data/` (`version: 1.3`, `license: OEEL-1`)

---

## 1. Dependencies Audit (`depends`)

Cross-checked against `/usr/lib/python3/dist-packages/odoo/addons` + `/mnt/extra-addons` in the running `odoo:20.0` container and `ir_module_module` in `odoo_dev`.

### A. `addons/corporate_gifts/__manifest__.py` (18 dependencies)

#### Installed (4)
| Module | Container Addons | `odoo_dev` State | `to_buy` | License |
| --- | --- | --- | --- | --- |
| `crm_iap_enrich` | Present | `installed` | `false` | `LGPL-3` |
| `crm_iap_mine` | Present | `installed` | `false` | `LGPL-3` |
| `sale_crm` | Present | `installed` | `false` | `LGPL-3` |
| `sale_purchase` | Present | `installed` | `false` | `LGPL-3` |

#### Free Community — Not Yet Installed (5)
| Module | Container Addons | `odoo_dev` State | `to_buy` | License |
| --- | --- | --- | --- | --- |
| `base_automation` | Present | `uninstalled` | `false` | `LGPL-3` |
| `purchase_product_matrix` | Present | `uninstalled` | `false` | `LGPL-3` |
| `sale_product_matrix` | Present | `uninstalled` | `false` | `LGPL-3` |
| `website_crm` | Present | `uninstalled` | `false` | `LGPL-3` |
| `website_sale` | Present | `uninstalled` | `false` | `LGPL-3` |

#### Missing / Enterprise-Locked (9)
| Module | Container Addons | `odoo_dev` State | `to_buy` | License / Notes |
| --- | --- | --- | --- | --- |
| `web_studio` | **Missing** | `uninstallable` | **`true`** | `OEEL-1` (Enterprise) |
| `crm_enterprise` | **Missing** | Not listed | — | Enterprise module |
| `documents_hr` | **Missing** | Not listed | — | Enterprise module |
| `documents_product` | **Missing** | Not listed | — | Enterprise module |
| `documents_project_sale` | **Missing** | Not listed | — | Enterprise module |
| `documents_spreadsheet` | **Missing** | Not listed | — | Enterprise module |
| `project_enterprise` | **Missing** | Not listed | — | Enterprise module |
| `sale_planning` | **Missing** | Not listed | — | Enterprise module |
| `base_industry_data` | Extracted sibling (`addons/`) | Not yet loaded | — | `OEEL-1`; **blocked by `knowledge`** (see below) |

### B. `addons/base_industry_data/__manifest__.py` (3 dependencies)

#### Installed (2)
| Module | Container Addons | `odoo_dev` State | `to_buy` | License |
| --- | --- | --- | --- | --- |
| `base` | Present | `installed` | `false` | `LGPL-3` |
| `hr` | Present | `installed` | `false` | `LGPL-3` |

#### Missing / Enterprise-Locked (1)
| Module | Container Addons | `odoo_dev` State | `to_buy` | License |
| --- | --- | --- | --- | --- |
| `knowledge` | **Missing** | `uninstallable` | **`true`** | `OEEL-1` (Enterprise) |

---

## 2. Files Referencing Missing / Enterprise Modules or `base.main_company`

### `addons/corporate_gifts/`
| File | Reference(s) |
| --- | --- |
| `addons/corporate_gifts/__manifest__.py` | Lists Enterprise `depends` (`crm_enterprise`, `documents_hr`, `documents_product`, `documents_project_sale`, `documents_spreadsheet`, `project_enterprise`, `sale_planning`, `web_studio`, `base_industry_data`), Enterprise `data`/`demo` XMLs, and `'license': 'OEEL-1'` |
| `addons/corporate_gifts/data/documents_folder.xml` | `model="documents.document"` (lines 3, 8, 13) and `ref('documents_project.document_project_folder', raise_if_not_found=False)` (lines 5, 10, 15) |
| `addons/corporate_gifts/data/project_project.xml` | `<field name="documents_folder_id" ref="documents_folder_*"/>` (lines 8, 22, 30) |
| `addons/corporate_gifts/data/ir_ui_menu.xml` | `id="knowledge.knowledge_menu_root"` (line 24) |
| `addons/corporate_gifts/data/knowledge_cover.xml` | `model="knowledge.cover"` (line 3) |
| `addons/corporate_gifts/data/knowledge_article.xml` | `model="knowledge.article"` (line 111), `knowledge_cover_2` (line 117), Document Management System text (line 94) |
| `addons/corporate_gifts/data/knowledge_article_favorite.xml` | `model="knowledge.article.favorite"` (line 3) |
| `addons/corporate_gifts/data/mail_message.xml` | `model="knowledge.article"` eval link to `/odoo/knowledge/` and `corporate_gifts.welcome_article` (lines 9–12) |
| `addons/corporate_gifts/data/planning_role.xml` | `model="planning.role"` (lines 3, 6, 9) |
| `addons/corporate_gifts/demo/planning_slot.xml` | `model="planning.slot"` and `planning_role_*` / `planning_slot_template_*` (70 references) |
| `addons/corporate_gifts/demo/planning_slot_template.xml` | `model="planning.slot.template"` and `planning_role_*` (9 references) |
| `addons/corporate_gifts/demo/res_company.xml` | **`base.main_company`** (line 3) — **overwrites company name to `Markd`** (and logo/address/email/phone) if demo data is ever loaded (not in `data/`) |

### `addons/base_industry_data/`
| File | Reference(s) |
| --- | --- |
| `addons/base_industry_data/__manifest__.py` | Depends on `knowledge`; loads `data/knowledge_tour.xml` and `static/src/js/my_tour.js`; `'license': 'OEEL-1'` |
| `addons/base_industry_data/data/knowledge_tour.xml` | Defines `web_tour.tour` record `knowledge_tour` (`industry_knowledge_tour`) |
| `addons/base_industry_data/static/src/js/my_tour.js` | Targets `.o_app[data-menu-xmlid="knowledge.knowledge_menu_root"]` (line 7) |

No file in `data/` of either module modifies `base.main_company`. Only `addons/corporate_gifts/demo/res_company.xml` modifies `base.main_company`.

---

## 3. Included `data` vs `demo` Files

### `corporate_gifts` — `data` (28 files)
- `data/ir_module_module_dependency.xml`
- `data/res_config_settings.xml` (enables `group_project_stages` and `group_product_variant`)
- `data/ir_attachment_pre.xml`
- `data/mail_template.xml`
- `data/product_public_category.xml`
- `data/project_task_type.xml`
- `data/documents_folder.xml` *(Enterprise: Documents)*
- `data/project_project.xml` *(references `documents_folder_id` — Enterprise)*
- `data/base_automation.xml`
- `data/ir_actions_server.xml`
- `data/planning_role.xml` *(Enterprise: Planning)*
- `data/product_template.xml`
- `data/product_attribute.xml`
- `data/product_attribute_value.xml`
- `data/product_template_attribute_line.xml`
- `data/product_product.xml`
- `data/product_image.xml`
- `data/sale_order_template.xml`
- `data/sale_order_template_line.xml`
- `data/knowledge_cover.xml` *(Enterprise: Knowledge)*
- `data/knowledge_article.xml` *(Enterprise: Knowledge)*
- `data/knowledge_article_favorite.xml` *(Enterprise: Knowledge)*
- `data/mail_message.xml` *(references `knowledge.article` — Enterprise)*
- `data/ir_attachment_post.xml`
- `data/crm_tag.xml`
- `data/website_view.xml`
- `data/website_menu.xml`
- `data/ir_ui_menu.xml` *(references `knowledge.knowledge_menu_root` — Enterprise)*

### `corporate_gifts` — `demo` (30 files)
- `demo/res_company.xml` *(overwrites `base.main_company` to `Markd`)*
- `demo/res_partner.xml`
- `demo/hr_employee.xml`
- `demo/crm_lead.xml`
- `demo/product_supplierinfo.xml`
- `demo/purchase_order.xml`
- `demo/purchase_order_line.xml`
- `demo/purchase_order_confirm.xml`
- `demo/sale_order.xml`
- `demo/sale_order_line.xml`
- `demo/sale_order_confirm.xml`
- `demo/planning_slot_template.xml` *(Enterprise: Planning)*
- `demo/planning_slot.xml` *(Enterprise: Planning)*
- `demo/ir_attachment_post.xml`
- `demo/payment_provider_demo_post.xml`
- `demo/website/website.xml`
- `demo/product_public_category.xml`
- `demo/product_template.xml`
- `demo/product_template_attribute_line.xml`
- `demo/product_image.xml`
- `demo/website/views/website_templates.xml`
- `demo/website/views/website_sale_templates.xml`
- `demo/website/assets.xml`
- `demo/website/images.xml`
- `demo/website/menu.xml`
- `demo/website/pages/home.xml`
- `demo/website/pages/services.xml`
- `demo/website/pages/contactus.xml`
- `demo/website/pages/contactus_thanks.xml`
- `demo/website/server_actions.xml`

### `base_industry_data` — `data` (3 files) & `demo` (5 files)
- **data:** `data/ir_module_module_dependency.xml`, `data/knowledge_tour.xml`, `data/res_partner_category.xml`
- **demo:** `demo/hr_employee.xml`, `demo/ir_cron.xml`, `demo/res_users.xml`, `demo/res_partner.xml`, `demo/res_partner_category.xml`

## Free CE Core Stack
- `corporate_gifts` (`to_buy = false`, LGPL-3): `base_automation, crm_iap_enrich, crm_iap_mine, purchase_product_matrix, sale_crm, sale_product_matrix, sale_purchase, website_crm, website_sale`
- `base_industry_data` (`to_buy = false`, already installed): `base, hr`
