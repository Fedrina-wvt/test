from odoo import models


class ResUsers(models.Model):
    _inherit = "res.users"

    def _has_multiple_groups(self, group_ids):
        res = super()._has_multiple_groups(group_ids)
        context = self.env.context
        if res and context.get("employee_module"):
            return False

        return res

    def write(self, values):
        context = self.env.context
        if context.get("employee_module"):
            values = {}
        return super().write(values)
