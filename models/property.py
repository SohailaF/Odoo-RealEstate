from email.policy import default

from odoo import models, fields, api
from datetime import timedelta
from odoo.exceptions import ValidationError, UserError

class Property(models.Model):
    _name = 'property'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Property model'

    name = fields.Char(string="Name", required=True)
    phone_number = fields.Integer(string="Phone Number", required=True)
    description = fields.Text()
    postcode = fields.Integer(string="Postcode", required=True)
    date_availability = fields.Date(default=fields.Date.today(), tracking=True)
    expected_date=fields.Date()
    is_late=fields.Boolean(default=False)
    expected_price = fields.Float(string="Expected Price", required=True)
    selling_price = fields.Float(required=True)
    bedrooms = fields.Integer()
    living_area = fields.Float()
    garage = fields.Boolean()
    garden = fields.Boolean()
    garden_area = fields.Float()
    garden_orientation = fields.Selection([
        ('north', 'North'),
        ('south', 'South'),
        ('east', 'East'),
        ('west', 'West')
    ])

    type_id = fields.Many2one('type')
    owners_id = fields.Many2one('owners')
    tags_ids = fields.Many2many('tags')
    offer = fields.Float(string='Offer')
    create_date = fields.Date()
    validity = fields.Integer(string="Validity")
    status = fields.Selection([
        ('accept', 'Accept'),
        ('refused', 'Refused')
    ], string="Status")

    total_area = fields.Float(compute='_compute_total_area')
    best_price = fields.Float(string="Best Price", compute='_compute_best_price', store=True)
    date_deadline = fields.Date(string="Deadline", compute='_compute_date_deadline',
                                inverse='_inverse_date_deadline', store=True)
    state = fields.Selection([
        ('draft', 'Draft'),
        ('sold', 'SOLD'),
        ('cancel', 'CANCEL'),
        ('close','Close'),
    ], string="State", default='draft')
    diff = fields.Float(string="Difference between expected and selling price", compute='_compute_diff', store=True)
    owner_number = fields.Integer(string="Owner Number", related="owners_id.phone_number", readonly=False, store=True)
    owner_address = fields.Char(string="Owner Address", related="owners_id.address")
    line_ids = fields.One2many('property.line', 'property_id', string="Lines")


    _sql_constraints = [
        ('positive_price', 'CHECK(expected_price>0)', 'Expected_price must be positive!'),
        ('unique_name', 'unique("name")', 'This name already exists!')
    ]

    @api.depends("living_area", "garden_area")
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    @api.depends('offer', 'selling_price')
    def _compute_best_price(self):
        for record in self:
            record.best_price = record.selling_price - (record.selling_price * (record.offer / 100))

    @api.depends('create_date', 'validity')
    def _compute_date_deadline(self):
        for record in self:
            if record.create_date and record.validity:
                record.date_deadline = record.create_date + timedelta(days=record.validity)
            else:
                record.date_deadline = False

    def _inverse_date_deadline(self):
        for record in self:
            if record.create_date and record.date_deadline:
                delta = record.date_deadline - record.create_date
                record.validity = delta.days
            else:
                record.validity = 0

    @api.onchange('garden')
    def _onchange_garden(self):
        for record in self:
            if record.garden:
                record.garden_area = 10
                record.garden_orientation = 'north'
            else:
                record.garden_area = 0
                record.garden_orientation = False

    def action_sold(self):
        for record in self:
          if record.state!='sold':
            record.state = 'sold'

    def action_cancel(self):
        for record in self:
           if record.state!='cancel':
            record.state = 'cancel'
    def action_close(self):
        for record in self:
            if record.state!='close':
                record.state= "close"

    @api.onchange('state')
    def _onchange_state(self):
        for record in self:
            if record.state not in ['cancel', 'sold']:
                record.state = 'draft'

    def action_accept(self):
        for record in self:
            record.status = 'accept'

    def action_refused(self):
        for record in self:
            record.status = 'refused'

    @api.constrains('expected_price')
    def _check_expected_price(self):
        for record in self:
            if record.expected_price < 0:
                raise ValidationError('Expected price must be positive!')

    @api.constrains('selling_price')
    def _check_selling_price(self):
        for record in self:
            if record.selling_price < (record.expected_price * 90 / 100):
                raise ValidationError("Selling Price can't be less than 90% of expected price!")

    @api.constrains('name')
    def _check_name(self):
        for record in self:
            existing = self.search([
                ('name', '=', record.name),
                ('id', '!=', record.id)
            ])
            if existing:
                raise ValidationError("Name already exists!")

    @api.depends('selling_price', 'expected_price')
    def _compute_diff(self):
        for record in self:
            record.diff = record.expected_price - record.selling_price

    def unlink(self):
        for record in self:
            if record.state in ['draft', 'cancel']:
                raise UserError('You can\'t delete this record!')
        return super(Property, self).unlink()


    def check_expected_selling_date(self):
        print(self)
        property_ids=self.search([])
        for record in property_ids:
            print(record)
            if record.expected_date and record.expected_date<fields.Date.today():
                is_late=True


    def action_env(self):
       print(self.env)
       print(self.env.user)
       print(self.env.company)
       print(self.env.lang)
       print(self.env.cr)
       self.env.cr.execute('''SELECT COUNT(*) FROM property''')
       print(self.env.cr.fetchone())
       print(self.env.context)
       print(self.env['owners'].create(
           {
               'name':"Khaled Zaki",
               'phone_number':"01076767",
               'address':'Egypt,Cairo'
           }
       ))


class PropertyLine(models.Model):
    _name = 'property.line'
    _description = 'Property Line'

    area = fields.Float(string="Area")
    description = fields.Char(string='Description')
    property_id = fields.Many2one('property')





