from odoo import fields, models


class ResUsers(models.Model):
    _inherit = "res.users"

    portal_employee = fields.Boolean(string="Employee")
    portal_attendance = fields.Boolean(string="Attendance")
    portal_leaves = fields.Boolean(string="Leaves")
    portal_payroll = fields.Boolean(string="Payroll")
