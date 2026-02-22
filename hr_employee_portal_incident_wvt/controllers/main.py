import logging

from odoo import http
from odoo.http import request

_logger = logging.getLogger(__name__)


class HrPortal(http.Controller):
    @http.route(
        ["/portal/incident/my"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_incident_my(self, **post):
        Incident = request.env["hr.incident"].sudo()
        employee_id = request.env.user.employee_id.id

        # Fetch latest 30 maintenance requests for this employee
        records = Incident.search(
            [("employee_id", "=", employee_id)],
            limit=30,
            order="id desc",
        )

        return request.render(
            "hr_employee_portal_incident_wvt.incident_my",
            {"records": records},
        )

    @http.route(
        ["/portal/incident/create"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_incident_create(self, **post):
        Incident = request.env["hr.incident"].sudo()
        Employee = request.env["hr.employee"].sudo()

        # If form is submitted
        if post:
            if post.get("employee_id"):
                post["employee_id"] = int(post["employee_id"])

            parties = []
            i = 0
            while f"party_name_{i}" in post:
                parties.append(
                    {
                        "name": post.get(f"party_name_{i}"),
                        "mobile": post.get(f"party_mobile_{i}"),
                        "address": post.get(f"party_address_{i}"),
                    }
                )

                # Remove the flat keys after processing
                post.pop(f"party_name_{i}", None)
                post.pop(f"party_mobile_{i}", None)
                post.pop(f"party_address_{i}", None)
                i += 1

            post["parties_ids"] = [(0, 0, vals) for vals in parties]
            Incident.create(post)
            return request.redirect("/portal/incident/my")

        # Initial form render
        domain = [
            ("company_id", "in", [request.env.company.id, False]),
            ("id", "in", [request.env.user.employee_id.id, False]),
        ]
        employees = Employee.search(domain)

        TypeField = request.env["hr.incident"]._fields["type"]
        types = TypeField.selection  # gives you list of tuples

        return request.render(
            "hr_employee_portal_incident_wvt.incident_create",
            {"employees": employees, "types": types},
        )

    @http.route(
        ["/portal/incident/download"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def portal_incident_download(self, certificate_id=None, action_type=None, **post):
        if not certificate_id or not action_type:
            return request.not_found()

        record = request.env["hr.incident"].sudo().browse(int(certificate_id))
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
                f'attachment; filename="Incident/Accident-{record.employee_id.name}.pdf"',
            ),
        ]
        return request.make_response(pdf_content, headers=pdfhttpheaders)
