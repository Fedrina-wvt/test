from odoo import models, fields, api


class HrExpenseSheet(models.Model):
    _inherit = 'hr.expense.sheet'

    def portal_can_approve(self):
        for rec in self:
            can_approve = False
            if self.env.user.employee_id.can_approve_expenses or self.env.user.id == rec.user_id.id:
                can_approve = True
            return can_approve


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    can_approve_expenses = fields.Boolean(string="Can Approve All Expenses")
    see_all_expenses = fields.Boolean(string="See All Expenses")


class HrEmployeePublic(models.Model):
    _inherit = 'hr.employee.public'

    can_approve_expenses = fields.Boolean(string="Can Approve All Expenses")
    see_all_expenses = fields.Boolean(string="See All Expenses")


