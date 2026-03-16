from odoo import models, api

class FinanceReport(models.Model):
    _name = 'finance.report'
    _description = 'Finance Report'

    @api.model
    def get_report(self):

        transactions = self.env['finance.transaction'].search([])

        total_income = sum(t.amount for t in transactions if t.type == 'income')
        total_expense = sum(t.amount for t in transactions if t.type == 'expense')

        profit = total_income - total_expense

        return {
            "total_income": total_income,
            "total_expense": total_expense,
            "profit": profit
        }