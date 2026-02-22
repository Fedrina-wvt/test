from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    portal_loan = fields.Boolean(string="Employee Loan")
