from odoo import models, fields, api

class FinanceTransaction(models.Model):
    _name = 'finance.transaction'
    _description = 'Financial Transaction'

    name = fields.Char(string="Transaction Name", required=True)
    date = fields.Date(string="Date")
    amount = fields.Float(string="Amount")

    type = fields.Selection([
        ('income', 'Income'),
        ('expense', 'Expense')
    ], string="Type")

    fund_id = fields.Many2one('finance.fund', string="Fund")

    description = fields.Text(string="Description")