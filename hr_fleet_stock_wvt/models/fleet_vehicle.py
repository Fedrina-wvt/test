from odoo import _, api, fields, models


class FleetVehicle(models.Model):
    _inherit = "fleet.vehicle"

    location_id = fields.Many2one("stock.location", string="Stock Location")
    moves_count = fields.Integer(compute="_compute_count_all", string="Moves Count")
    picking_count = fields.Integer(
        compute="_compute_count_all", string="Transfer Count"
    )
    picking_ids = fields.One2many("stock.picking", "vehicle_id", string="Pickings")
    product_ids = fields.Many2many(
        "product.product", string="Products", compute="_compute_products"
    )

    @api.depends("picking_ids")
    def _compute_products(self):
        for rec in self:
            rec.product_ids = (
                rec.picking_ids.mapped("move_line_ids").mapped("product_id").ids
            )

    def _compute_count_all(self):
        res = super()._compute_count_all()
        for vehicle in self:
            vehicle.moves_count = len(vehicle.picking_ids.mapped("move_line_ids"))
            vehicle.picking_count = len(vehicle.picking_ids)

        return res

    @api.model_create_multi
    def create(self, vals_list):
        res = super().create(vals_list)

        if res:
            res._create_stock_location()
        return res

    def _create_stock_location(self):
        location = self.env.ref(
            f"hr_fleet_stock_wvt.stock_location_flt_{self.company_id.id}"
        )
        for rec in self:
            new_location = (
                self.env["stock.location"]
                .sudo()
                .create(
                    {
                        "name": rec.name,
                        "usage": "internal",
                        "location_id": location.id,
                    }
                )
            )
            rec.location_id = new_location

    def action_open_moves(self):
        view_id = self.env.ref("stock.view_stock_move_line_detailed_operation_tree").id
        return {
            "name": _("Detailed Operations"),
            "view_mode": "list",
            "type": "ir.actions.act_window",
            "res_model": "stock.move.line",
            "views": [(view_id, "list")],
            "domain": [("id", "in", self.picking_ids.mapped("move_line_ids").ids)],
        }

    # def action_view_pickings(self):
    #     self.ensure_one()
    #
    #     # Get default location for this company
    #     location = self.location_id
    #
    #     # Find pickings for this location
    #     picking = self.env["stock.picking"].search(
    #         [("location_dest_id", "=", location.id)],
    #         limit=1
    #     )
    #
    #     picking_type = self.env.ref("stock.picking_type_internal")
    #
    #     # Force open form view
    #     form_view = self.env.ref("stock.view_picking_form")
    #
    #     result = {
    #         "type": "ir.actions.act_window",
    #         "res_model": "stock.picking",
    #         "view_mode": "form",
    #         "views": [(form_view.id, "form")],
    #         "target": "current",
    #         "context": {
    #             'default_vehicle_id': self.id,
    #             "default_partner_id": self.driver_id.id,
    #             "default_origin": self.name,
    #             "default_picking_type_id": picking_type.id,
    #             "default_location_id": picking_type.default_location_src_id.id,
    #             "default_location_dest_id": location.id,
    #         },
    #     }
    #
    #     # If an existing picking exists → open it
    #     if picking:
    #         result["res_id"] = picking.id
    #
    #     return result

    def action_view_pickings(self):
        self.ensure_one()

        location = self.location_id
        picking_type = self.env.ref("stock.picking_type_internal")
        form_view = self.env.ref("stock.view_picking_form")

        # Base action (default = create form)
        action = {
            "type": "ir.actions.act_window",
            "name": _("Stock Transfers"),
            "res_model": "stock.picking",
            "view_mode": "form",
            "views": [(form_view.id, "form")],
            "target": "current",
            "context": {
                "default_vehicle_id": self.id,
                "default_partner_id": self.driver_id.id,
                "default_origin": self.name,
                "default_picking_type_id": picking_type.id,
                "default_location_id": picking_type.default_location_src_id.id,
                "default_location_dest_id": location.id,
            },
        }

        # Find pickings for this vehicle
        pickings = self.env["stock.picking"].search([("vehicle_id", "=", self.id)])

        # If there are pickings → update action to open list view
        if pickings:
            action.update(
                {
                    "view_mode": "list,form",
                    "views": [],
                    "domain": [("id", "in", pickings.ids)],
                    "target": "current",
                }
            )

        return action
