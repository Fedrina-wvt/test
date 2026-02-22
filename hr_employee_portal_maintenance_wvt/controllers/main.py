import logging

from odoo import fields, http
from odoo.http import request

_logger = logging.getLogger(__name__)


class HrPortal(http.Controller):
    @http.route(
        ["/portal/maintenance/my"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_maintenance_my(self, **post):
        MaintenanceRequest = request.env["maintenance.request"].sudo()
        employee_id = request.env.user.employee_id.id

        # Fetch latest 30 maintenance requests for this employee
        records = MaintenanceRequest.search(
            [("employee_id", "=", employee_id)],
            limit=30,
            order="id desc",
        )
        return request.render(
            "hr_employee_portal_maintenance_wvt.maintenance_my",
            {"records": records},
        )

    @http.route(
        ["/portal/maintenance/create"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_maintenance_create(self, **post):
        MaintenanceRequest = request.env["maintenance.request"].sudo()
        Equipment = request.env["maintenance.equipment"].sudo()

        # If form is submitted
        if post:
            if post.get("equipment_id"):
                post["equipment_id"] = int(post["equipment_id"])

            MaintenanceRequest.create(post)
            return request.redirect("/portal/maintenance/my")

        # Initial form render
        categories = Equipment.search(
            [
                ("company_id", "in", [request.env.company.id, False]),
            ]
        )

        return request.render(
            "hr_employee_portal_maintenance_wvt.maintenance_create",
            {
                "categories": categories,
                "today_formatted_date": fields.Date.today().strftime("%Y-%m-%d"),
            },
        )
