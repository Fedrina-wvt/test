from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    portal_expense = fields.Boolean(string="Expenses")
