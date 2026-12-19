# Part of Office Custom Suite. See LICENSE file for full copyright and licensing details.
{
    'name': 'Office Custom Suite',
    'version': '20.0.1.0.1',
    'category': 'Customizations',
    'summary': 'Custom internal tools and role structure for office operations',
    'description': """
Office Custom Suite
===================
Base module providing the Office Staff / Office Manager security group
hierarchy and access-control scaffold for custom internal tools.

Note for Odoo 20.0:

- Model access rules and record rules are unified under ``ir.access``
  (``security/ir.access.csv``). Legacy ``ir.model.access.csv`` does not exist
  in Odoo 20.0.
""",
    'author': 'arsianorg',
    'license': 'LGPL-3',
    'depends': [
        'base',
    ],
    'data': [
        'security/office_security.xml',
        'security/ir.access.csv',
    ],
    'post_init_hook': '_post_init_hook',
    'installable': True,
    'application': True,
}
