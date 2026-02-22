from odoo import fields, models


class HrExpense(models.Model):
    _inherit = 'hr.expense'

    def portal_can_approve(self):
        self.ensure_one()
        return bool(self.env.user.employee_id.can_approve_expenses or self.env.user.id == self.user_id.id)


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    can_approve_expenses = fields.Boolean(string="Can Approve All Expenses")
    see_all_expenses = fields.Boolean(string="See All Expenses")


class HrEmployeePublic(models.Model):
    _inherit = 'hr.employee.public'

    can_approve_expenses = fields.Boolean(string="Can Approve All Expenses")
    see_all_expenses = fields.Boolean(string="See All Expenses")
