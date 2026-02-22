from odoo import fields, models


class HrApplicant(models.Model):
    _inherit = "hr.applicant"

    facebook_profile = fields.Char("Facebook Profile", readonly=False)
    instagram_profile = fields.Char("Instagram Profile", readonly=False)
