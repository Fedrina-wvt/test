from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    equipment_location_id = fields.Many2one(
        related="company_id.equipment_location_id", readonly=False
    )
