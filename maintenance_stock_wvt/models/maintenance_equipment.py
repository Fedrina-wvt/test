from odoo import _, api, fields, models


class MaintenanceEquipment(models.Model):
    _inherit = "maintenance.equipment"

    location_id = fields.Many2one(
        related="company_id.equipment_location_id", string="Destination Location"
    )
    warehouse_id = fields.Many2one(related="location_id.warehouse_id")
    lot_stock_id = fields.Many2one(
        related="warehouse_id.lot_stock_id", string="Source Location"
    )
    product_id = fields.Many2one("product.product", string="Product")
    tracking = fields.Selection(related="product_id.tracking", string="Tracking")
    lot_id = fields.Many2one("stock.lot", string="Lot/Serial")
    moves_count = fields.Integer(compute="_compute_count_all", string="Moves Count")
    picking_count = fields.Integer(
        compute="_compute_count_all", string="Transfer Count"
    )
    picking_ids = fields.One2many("stock.picking", "equipment_id", string="Pickings")

    @api.onchange("lot_id")
    def _onchange_lot_id(self):
        for rec in self:
            rec.serial_no = rec.lot_id.name

    def _compute_count_all(self):
        for rec in self:
            rec.moves_count = len(rec.picking_ids.mapped("move_line_ids"))
            rec.picking_count = len(rec.picking_ids)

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

    def _prepare_picking_values(self):
        partner = (
            self.employee_id.user_partner_id or self.employee_id.related_partner_id
        )

        picking_type = self.warehouse_id.int_type_id

        context = {
            "default_equipment_id": self.id,
            "default_partner_id": partner.id,
            "default_origin": self.name,
            "default_picking_type_id": picking_type.id,
            "default_location_id": picking_type.default_location_src_id.id,
            "default_location_dest_id": self.location_id.id,
            "default_move_ids": [
                (
                    0,
                    0,
                    {
                        "name": self.name,
                        "product_id": self.product_id.id,
                        "product_uom_qty": 1,
                        "product_uom": self.product_id.uom_id.id,
                        "lot_ids": self.lot_id.ids,
                    },
                )
            ],
        }

        return context

    def action_view_pickings(self):
        self.ensure_one()
        form_view = self.env.ref("stock.view_picking_form")
        context = self._prepare_picking_values()

        # Base action (Create form)
        action = {
            "type": "ir.actions.act_window",
            "name": _("Stock Transfers"),
            "res_model": "stock.picking",
            "target": "current",
            "context": context,
            "view_mode": "form",
            "views": [(form_view.id, "form")],
        }

        # Existing pickings for this equipment
        pickings = self.env["stock.picking"].search([("equipment_id", "=", self.id)])

        # If exist → open list view instead
        if pickings:
            action.update(
                {
                    "view_mode": "list,form",
                    "views": [],
                    "domain": [("id", "in", pickings.ids)],
                }
            )

        return action
