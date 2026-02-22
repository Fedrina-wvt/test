from odoo import fields, models


class HrWorkTerritory(models.Model):
    _name = "hr.work.territory"
    _description = "Work Territory"
    _order = "name"

    active = fields.Boolean(default=True)
    name = fields.Char(string="Work Territory", required=True)
    company_id = fields.Many2one(
        "res.company", required=True, default=lambda self: self.env.company
    )
    address_ids = fields.Many2many(
        "res.partner", required=True, string="Work Address", check_company=True
    )
