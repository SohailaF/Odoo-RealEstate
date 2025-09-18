from odoo import models,fields

class Owner(models.Model):
    _name='owners'
    _description='Owners Model'

    name=fields.Char(string='Name')
    phone_number=fields.Integer(string='Phone Number')
    email=fields.Char(string='Email')
    address=fields.Char(string='Address')