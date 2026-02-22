from odoo import fields, models


class HrEmployeeBase(models.AbstractModel):
    _inherit = "hr.employee.base"

    alias = fields.Char()
    territory_id = fields.Many2one("hr.work.territory", string="Work Territory")

    def write(self, vals):
        return super(HrEmployeeBase, self.with_context(employee_module=True)).write(
            vals
        )
