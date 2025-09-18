from odoo import models,fields

class Type(models.Model):
    _name="type"
    _description="Property type"


    property_types=fields.Selection([
        ('house','House'),
        ('apartment','Apartment'),
        ('residential','Residential'),
        ('castle','Castle'),
        ('villa','Villa'),
        ('chalet','Chalet'),
        ('other','Other'),
    ])

    property_ids=fields.One2many('property','type_id')



