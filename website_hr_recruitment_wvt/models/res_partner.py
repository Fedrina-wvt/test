from odoo import fields, models


class ResPartner(models.Model):
    _inherit = "res.partner"

    linkedin_profile = fields.Char()
    facebook_profile = fields.Char()
    instagram_profile = fields.Char()
