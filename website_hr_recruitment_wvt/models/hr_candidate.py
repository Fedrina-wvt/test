from odoo import fields, models


class HrCandidate(models.Model):
    _inherit = "hr.candidate"

    facebook_profile = fields.Char("Facebook Profile")
    instagram_profile = fields.Char("Instagram Profile")
