from odoo import models,fields,api
from odoo.api import constrains


class ResPartner(models.Model):
    _inherit='res.partner'

    price=fields.Float(string="Price",compute="_compute_price",store=True)

    property_id=fields.Many2one('property')




    @api.depends('property_id')
    def _compute_price(self):
        for record in self:
            record.price=record.property_id.selling_price


