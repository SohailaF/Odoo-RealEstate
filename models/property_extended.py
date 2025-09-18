from odoo import models, fields, api

class PropertyExtended(models.Model):
    _inherit = 'property'

    balcony_area = fields.Float(string="Balcony Area")

    @api.depends('balcony_area', 'garden_area', 'living_area')
    def _compute_total_area(self):
        # استدعاء الحساب الأصلي من الموديل الأساسي
        super(PropertyExtended, self)._compute_total_area()
        # إضافة البلكونة على الحساب
        for record in self:
            record.total_area += record.balcony_area

