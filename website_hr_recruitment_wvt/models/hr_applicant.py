from odoo import fields, models


class HrApplicant(models.Model):
    _inherit = "hr.applicant"

    facebook_profile = fields.Char(
        related="candidate_id.facebook_profile", readonly=False
    )
    instagram_profile = fields.Char(
        related="candidate_id.instagram_profile", readonly=False
    )
