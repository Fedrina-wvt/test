import logging

from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class HrPortal(http.Controller):
    @http.route(
        ["/portal/certificate/my"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_certificate_my(self, **post):
        Certificate = request.env["salary.certificate.master"].sudo()
        employee_id = request.env.user.employee_id.id

        # Fetch latest 30 maintenance requests for this employee
        records = Certificate.search(
            [("empl_id", "=", employee_id)],
            limit=30,
            order="id desc",
        )

        # if post.get('id'):
        #     record = request.env['salary.certificate.master'].sudo().browse(int(post['id']))
        #     if post.get('action_type') == 'action_submit_expenses':
        #         record.action_report_salary_certificate_letter()

        return request.render(
            "hr_employee_portal_certificate_wvt.certificate_my",
            {"records": records},
        )

    @http.route(
        ["/portal/certificate/create"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_certificate_create(self, **post):
        Certificate = request.env["salary.certificate.master"].sudo()
        Employee = request.env["hr.employee"].sudo()

        # If form is submitted
        if post:
            if post.get("empl_id"):
                post["empl_id"] = int(post["empl_id"])

            Certificate.create(post)
            return request.redirect("/portal/certificate/my")

        # Initial form render
        domain = [
            ("company_id", "in", [request.env.company.id, False]),
            ("id", "in", [request.env.user.employee_id.id, False]),
        ]
        employees = Employee.search(domain)

        TypeField = request.env["salary.certificate.master"]._fields["type"]
        types = TypeField.selection  # gives you list of tuples

        return request.render(
            "hr_employee_portal_certificate_wvt.certificate_create",
            {"employees": employees, "types": types},
        )

    @http.route(
        ["/portal/certificate/download"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def portal_certificate_download(
        self, certificate_id=None, action_type=None, **post
    ):
        if not certificate_id or not action_type:
            return request.not_found()

        record = (
            request.env["salary.certificate.master"].sudo().browse(int(certificate_id))
        )
        if not record.exists():
            return request.not_found()

        pdf_content = (
            request.env["ir.actions.report"]
            .sudo()
            ._render_qweb_pdf(
                "hr_salary_certificate.action_report_salary_certificate_letter",
                [record.id],
            )[0]
        )

        # Build response
        pdfhttpheaders = [
            ("Content-Type", "application/pdf"),
            ("Content-Length", len(pdf_content)),
            (
                "Content-Disposition",
                f'attachment; filename="Salary-Certificate-{record.empl_id.name}.pdf"',
            ),
        ]
        return request.make_response(pdf_content, headers=pdfhttpheaders)
