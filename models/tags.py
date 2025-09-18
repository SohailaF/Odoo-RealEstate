from odoo import models,fields

class Tags(models.Model):
    _name='tags'
    _description='Tags'


    tags_name=fields.Char(string='Tag')

