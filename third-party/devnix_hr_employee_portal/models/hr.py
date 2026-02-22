from odoo import fields, models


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
