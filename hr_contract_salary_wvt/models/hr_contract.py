from odoo import fields, models


class HrContract(models.Model):
    _inherit = "hr.contract"

    sequence = fields.Integer(default=10)
