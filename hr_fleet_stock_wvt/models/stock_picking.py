from odoo import fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    vehicle_id = fields.Many2one("fleet.vehicle", string="Vehicle")


class StockMove(models.Model):
    _inherit = "stock.move"

    vehicle_id = fields.Many2one(related="picking_id.vehicle_id")
