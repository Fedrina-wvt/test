import base64
import io

import xlsxwriter

from odoo import fields, models
from odoo.exceptions import UserError


class WpsReportWizard(models.TransientModel):
    _name = "wps.report.wizard"
    _description = "WPS Report Wizard"

    batch_id = fields.Many2one("hr.payslip.run", string="Payslip Batch", required=True)
    file_data = fields.Binary("File", readonly=True)
    file_name = fields.Char("Filename", readonly=True)

    def generate_excel(self):
        if not self.batch_id:
            raise UserError("Please select a batch.")

        output = io.BytesIO()
        workbook = xlsxwriter.Workbook(output, {"in_memory": True})
        sheet = workbook.add_worksheet("WPS Report")

        # Formats
        bold_format = workbook.add_format({"bold": True, "font_color": "red"})
        money_format = workbook.add_format({"num_format": "#,##0.00"})

        # Headers
        headers = [
            "Employee ID Type",
            "Employee ID",
            "Reference Number",
            "Employee Name",
            "Employee BIC",
            "Employee Account/IBAN",
            "Salary Frequency",
            "Number of Working days",
            "Net Salary",
            "Basic Salary",
            "Extra hours",
            "Extra income",
            "Deductions",
            "Social Security Deductions",
            "Notes / Comments",
        ]
        for col, header in enumerate(headers):
            sheet.write(0, col, header, bold_format)

        row = 1

        # Data rows
        for payslip in self.batch_id.slip_ids:
            employee = payslip.employee_id

            bank_account = (
                employee.bank_account_id.acc_number if employee.bank_account_id else ""
            )
            bank_bic = (
                employee.bank_account_id.bank_id.bic
                if employee.bank_account_id and employee.bank_account_id.bank_id
                else ""
            )
            employee_id = employee.x_studio_oman_id or ""
            reference = payslip.name or ""
            employee_name = employee.name or ""
            salary_frequency = "M"
            worked_days = sum(payslip.worked_days_line_ids.mapped("number_of_days"))

            basic_salary = sum(
                line.total for line in payslip.line_ids if line.code == "BASIC"
            )
            net_salary = sum(
                line.total for line in payslip.line_ids if line.code == "NET"
            )
            deductions = sum(
                abs(line.total) for line in payslip.line_ids if line.code == "DEDUCTION"
            )
            extra_income = sum(
                abs(line.total) for line in payslip.line_ids if line.code == "ALLOWANCE"
            )

            notes = payslip.note

            data_row = [
                "C",  # Static
                employee_id,
                reference,  # Reference Number blank
                employee_name,
                bank_bic,
                bank_account,
                salary_frequency,
                worked_days,
                net_salary,
                basic_salary,
                "",  # Extra hours blank
                extra_income,
                deductions,
                "",  # Social security blank
                notes,
            ]

            for col, value in enumerate(data_row):
                if isinstance(value, (int, float)):
                    sheet.write(row, col, value, money_format)
                else:
                    sheet.write(row, col, value)

            row += 1

        workbook.close()
        output.seek(0)
        file_data = base64.b64encode(output.read())
        output.close()

        self.file_data = file_data
        self.file_name = "wps_report.xlsx"

        return {
            "type": "ir.actions.act_window",
            "res_model": "wps.report.wizard",
            "view_mode": "form",
            "res_id": self.id,
            "target": "new",
        }
