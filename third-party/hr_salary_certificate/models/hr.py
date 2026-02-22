# -*- coding: utf-8 -*-
from odoo import models, fields, api, _
from datetime import date,datetime
from odoo.exceptions import ValidationError


class SalaryCertificate(models.Model):
	_name = "salary.certificate.master"

	name = fields.Char(string="Name")
	empl_id = fields.Many2one("hr.employee",string="Employee")
	date_of_joining = fields.Date(string="Date of Joining")
	salary = fields.Float(string="Salary")
	purpose_of_certificate = fields.Char(string="Purpose of Certificate")
	director_id = fields.Many2one("hr.employee",string="Managing Director")
	currency_id = fields.Many2one("res.currency",string="Currency",default=lambda x:x.env.company.currency_id)
	issued_date =  fields.Date(string="Issued Date",default=lambda x: datetime.now().date())
	company_id = fields.Many2one("res.company",default=lambda x:x.env.company.id,string="Company")

	@api.onchange("salary")
	def onchange_salary(self):
		if self.salary and self.salary < 0:
			raise ValidationError(_("Salary shouldn't be negative!"))