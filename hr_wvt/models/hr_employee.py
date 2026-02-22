from odoo import fields, models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    alias = fields.Char()

    def write(self, vals):
        return super(HrEmployee, self.with_context(employee_module=True)).write(vals)

    def _compute_display_name(self):
        res = super()._compute_display_name()

        for employee in self:
            if employee.alias:
                employee.display_name = f"{employee.display_name} ({employee.alias})"

        return res
