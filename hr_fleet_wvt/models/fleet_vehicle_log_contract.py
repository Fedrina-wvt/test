from odoo import fields, models


class FleetVehicleLogContract(models.Model):
    _inherit = "fleet.vehicle.log.contract"

    tag_ids = fields.Many2many(related="vehicle_id.tag_ids", readonly=False)
