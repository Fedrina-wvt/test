from odoo import models


class HrApplicant(models.Model):
    _inherit = "hr.applicant"

    def _get_contract_template(self):
        res = super()._get_contract_template()

        contract_template = self.job_id.default_contract_id if self.job_id else False
        if not contract_template:
            res = self.env["hr.contract"].search(
                domain=[
                    ("company_id", "=", self.company_id.id),
                    ("employee_id", "=", False),
                ],
                order="sequence",
                limit=1,
            )
        return res
