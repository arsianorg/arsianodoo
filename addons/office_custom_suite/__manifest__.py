# Part of Office Custom Suite. See LICENSE file for full copyright and licensing details.
{
    'name': 'Office Custom Suite',
    'version': '20.0.2.0.0',
    'category': 'Customizations',
    'summary': 'ARSIAN Corporate Gifts core workflows, branding/artwork fields, and India GST defaults',
    'description': """
Office Custom Suite
===================
ARSIAN Corporate Gifts Core v1 built strictly on Odoo 20.0 Community Edition:

- Bundles the free Community stack (CRM, Sales, Purchase, Product Matrices,
  Inventory, Manufacturing/Kits, Projects, Invoicing, Indian GST, Automations).
- Initializes default company ``ARSIAN`` with India / INR and ``l10n_in`` CoA.
- Adds branding, print method, artwork status, and target dispatch date fields
  to Sales Orders and Order Lines.
- Hides paid Enterprise (``to_buy = True``) cards from the Apps window.
- Provides Office Staff / Office Manager security roles using Odoo 20.0
  ``res.groups.privilege`` and ``security/ir.access.csv``.
""",
    'author': 'arsianorg',
    'license': 'LGPL-3',
    'depends': [
        'base',
        'crm',
        'sale_management',
        'sale_crm',
        'purchase',
        'sale_purchase',
        'sale_product_matrix',
        'purchase_product_matrix',
        'stock',
        'mrp',
        'sale_project',
        'account',
        'l10n_in',
        'base_automation',
    ],
    'data': [
        'security/office_security.xml',
        'security/ir.access.csv',
        'views/sale_order_views.xml',
        'views/ir_module_views.xml',
    ],
    'post_init_hook': '_post_init_hook',
    'installable': True,
    'application': True,
}
