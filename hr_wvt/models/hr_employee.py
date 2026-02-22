from odoo import models


class HrEmployee(models.Model):
    _inherit = "hr.employee"

    def _compute_display_name(self):
        res = super()._compute_display_name()

        for employee in self:
            if employee.alias:
                employee.display_name = f"{employee.display_name} ({employee.alias})"

        return res
