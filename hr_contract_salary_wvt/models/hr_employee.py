from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    sequence = fields.Integer(default=10)
