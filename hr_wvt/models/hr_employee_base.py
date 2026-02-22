from odoo import fields, models


class HrEmployeeBase(models.AbstractModel):
    _inherit = "hr.employee.base"

    alias = fields.Char()

    def write(self, vals):
        return super(HrEmployeeBase, self.with_context(employee_module=True)).write(
            vals
        )
