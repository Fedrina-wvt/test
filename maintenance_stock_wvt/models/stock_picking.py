from odoo import fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    equipment_id = fields.Many2one("maintenance.equipment", string="Equipment")


class StockMove(models.Model):
    _inherit = "stock.move"

    equipment_id = fields.Many2one(related="picking_id.equipment_id")
