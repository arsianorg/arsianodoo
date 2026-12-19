# Part of Office Custom Suite. See LICENSE file for full copyright and licensing details.

from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    arsian_target_dispatch_date = fields.Date(
        string="Target Dispatch Date",
        tracking=True,
    )
    arsian_artwork_status = fields.Selection(
        selection=[
            ('pending_artwork', 'Pending Artwork'),
            ('proof_sent', 'Proof Sent'),
            ('revision_needed', 'Revision Needed'),
            ('approved', 'Approved'),
            ('not_required', 'Not Required'),
        ],
        string="Artwork Status",
        default='pending_artwork',
        tracking=True,
    )
    arsian_branding_notes = fields.Text(
        string="Branding & Packaging Notes",
    )


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    arsian_print_method = fields.Selection(
        selection=[
            ('none', 'None'),
            ('screen_print', 'Screen Print'),
            ('laser_engrave', 'Laser Engraving'),
            ('uv_print', 'UV Print'),
            ('deboss_emboss', 'Deboss / Emboss'),
            ('embroidery', 'Embroidery'),
            ('sticker_sleeve', 'Custom Sleeve / Sticker'),
            ('custom', 'Custom'),
        ],
        string="Print Method",
        default='none',
    )
    arsian_branding_spec = fields.Char(
        string="Logo Placement / Spec",
    )
    arsian_artwork_file = fields.Binary(
        string="Artwork File",
        attachment=True,
    )
    arsian_artwork_filename = fields.Char(
        string="Artwork Filename",
    )
