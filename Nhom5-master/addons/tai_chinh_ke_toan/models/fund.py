from odoo import models, fields

class FinanceFund(models.Model):
    _name = 'finance.fund'
    _description = 'Finance Fund'

    name = fields.Char(string="Ten quy", required=True)

    type = fields.Selection([
        ('cash','Quy tien mat'),
        ('bank','Quy ngan hang')
    ], string="Loai quy")

    balance = fields.Float(string="So du")