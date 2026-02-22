from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    portal_certificate = fields.Boolean(string="Certificates")
