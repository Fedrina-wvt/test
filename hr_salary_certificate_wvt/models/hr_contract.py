from odoo import fields, models


class HrContract(models.Model):
    _inherit = "hr.contract"

    certificate_ids = fields.One2many(
        "salary.certificate.master", "contract_id", string="Salary Certificates"
    )
    salary_certificate_count = fields.Integer(
        compute="_compute_salary_certificate_count", string="Salary Certificate Count"
    )

    def _compute_salary_certificate_count(self):
        for contract in self:
            contract.salary_certificate_count = len(contract.certificate_ids)

    def action_open_salary_certificates(self):
        self.ensure_one()

        action = self.env["ir.actions.actions"]._for_xml_id(
            "hr_salary_certificate.salary_certificate_master_action"
        )
        domain = [("empl_id", "=", self.employee_id.id)]
        salary_certificates = self.env["salary.certificate.master"].search(
            domain, limit=1
        )

        # Always set context and target
        action.update(
            {
                "context": {"default_empl_id": self.employee_id.id},
                "target": "current",
            }
        )

        if salary_certificates:
            # Open list view filtered by employee
            action["domain"] = domain
        else:
            # Open form view for creating a new record
            action.update(
                {
                    "view_mode": "form",
                    "views": [(False, "form")],
                    "res_id": False,
                }
            )

        return action
