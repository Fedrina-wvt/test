from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    portal_maintenance = fields.Boolean(string="Maintenance")
