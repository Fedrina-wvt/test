import logging

from odoo import fields, http
from odoo.http import request

_logger = logging.getLogger(__name__)


class HrPortal(http.Controller):
    @http.route(
        ["/portal/loan/my"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_loan_my(self, **post):
        HrLoan = request.env["hr.loan"].sudo()
        employee_id = request.env.user.employee_id.id

        # Fetch latest 30 maintenance requests for this employee
        records = HrLoan.search(
            [("employee_id", "=", employee_id)],
            limit=30,
            order="id desc",
        )
        return request.render(
            "hr_employee_portal_loan_wvt.loan_my",
            {"records": records},
        )

    @http.route(
        ["/portal/loan/create"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_loan_create(self, **post):
        request.env["hr.loan"].sudo()
        Employee = request.env["hr.employee"].sudo()

        # Initial form render
        domain = [
            ("company_id", "in", [request.env.company.id, False]),
            ("id", "in", [request.env.user.employee_id.id, False]),
        ]
        employees = Employee.search(domain)

        currencies = request.env["res.currency"].search([("active", "=", "True")])
        today_formatted_date = fields.Date.today().strftime("%Y-%m-%d")

        # If form is submitted
        if post:
            action = post.pop("action", False)

            # Convert many2one ids
            for field in ["employee_id", "currency_id", "loan_id"]:
                if post.get(field):
                    post[field] = int(post[field])

            Loan = request.env["hr.loan"].sudo()
            loan, installments = None, None

            if action == "compute":
                loan = Loan.create(post)
                loan.action_compute_installment()
                installments = loan.loan_line_ids

            elif action == "recompute" and post.get("loan_id"):
                loan_id = post.pop("loan_id")
                loan = Loan.browse(loan_id)
                if loan.exists():
                    loan.write(post)
                    loan.action_compute_installment()
                    installments = loan.loan_line_ids

            elif action == "submit" and post.get("loan_id"):
                loan = Loan.browse(post["loan_id"])
                if loan.exists():
                    loan.state = "waiting_approval_1"
                return request.redirect("/portal/loan/my")

            # Render only if we have a loan (compute/recompute paths)
            if loan:
                return request.render(
                    "hr_employee_portal_loan_wvt.loan_create",
                    {
                        "employees": employees,
                        "currencies": currencies,
                        "today_formatted_date": today_formatted_date,
                        "loan": loan,
                        "installments": installments,
                    },
                )

        return request.render(
            "hr_employee_portal_loan_wvt.loan_create",
            {
                "currencies": currencies,
                "employees": employees,
                "today_formatted_date": today_formatted_date,
            },
        )
