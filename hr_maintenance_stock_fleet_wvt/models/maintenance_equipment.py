from odoo import fields, models


class MaintenanceEquipment(models.Model):
    _inherit = "maintenance.equipment"

    equipment_assign_to = fields.Selection(
        selection_add=[("fleet", "Vehicle")], ondelete={"fleet": "set default"}
    )
    fleet_id = fields.Many2one("fleet.vehicle", string="Vehicle")

    def _prepare_picking_values(self):
        res = super()._prepare_picking_values()

        if self.equipment_assign_to == "fleet":
            res.update(
                {
                    "default_partner_id": self.fleet_id.driver_id.id,
                    "default_location_dest_id": self.fleet_id.location_id.id,
                    "default_vehicle_id": self.fleet_id.id,
                }
            )

        return res
