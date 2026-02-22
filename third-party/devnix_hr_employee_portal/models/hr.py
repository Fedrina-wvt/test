from odoo import models, fields, api


class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    work_latitude = fields.Char(string="Latitude")
    work_longitude = fields.Char(string="Longitude")


class HrEmployeePublic(models.Model):
    _inherit = 'hr.employee.public'

    work_latitude = fields.Char(string="Latitude")
    work_longitude = fields.Char(string="Longitude")


class HrAttendance(models.Model):
    _inherit = 'hr.attendance'

    latitude = fields.Char(string="Latitude")
    longitude = fields.Char(string="Longitude")


class HrPayslipRun(models.Model):
    _inherit = 'hr.payslip.run'

    emp_ids = fields.Many2many('hr.employee', string="Latitude")

