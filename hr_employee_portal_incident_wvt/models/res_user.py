from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    portal_incident = fields.Boolean(string="Incident/Accident")
