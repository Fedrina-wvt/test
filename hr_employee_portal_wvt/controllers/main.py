import base64
import datetime

from odoo import http
from odoo.http import request

from odoo.addons.devnix_hr_employee_portal.controllers.main import HrPortal


class HrPortalLeaves(HrPortal):
    @http.route(
        ["/portal/leaves/create"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_leaves_create(self, **post):
        def generate_full_day():
            hours_values = []
            current_time = datetime.datetime.strptime("12:00 AM", "%I:%M %p")
            time_increment = datetime.timedelta(minutes=30)
            half_hour_value = 0.0

            for _ in range(48):  # 24 hours * 2 (half-hour increments)
                time_label = (
                    current_time.strftime("%I:%M %p").lstrip("0").replace(" 0", " ")
                )
                hours_values.append((half_hour_value, time_label))
                current_time += time_increment
                half_hour_value += 0.5
            return hours_values

        types = (
            request.env["hr.leave.type"]
            .sudo()
            .search(
                [
                    ("company_id", "in", [request.env.company.id, False]),
                    "|",
                    ("requires_allocation", "=", "no"),
                    ("has_valid_allocation", "=", True),
                ]
            )
        )
        hours_values = generate_full_day()
        if post:
            attachments = request.httprequest.files.getlist("attachments")
            post.pop("attachments", None)
            post["holiday_status_id"] = int(post["holiday_status_id"])
            post["employee_id"] = request.env.user.employee_id.id
            post["date_from"] = post["request_date_from"]
            if post["request_date_to"] != "":
                post["date_to"] = post["request_date_to"]
            else:
                post["request_date_to"] = post["request_date_from"]
                post["date_to"] = post["request_date_from"]
            if post.get("request_date_from_period") == "":
                del post["request_date_from_period"]
            if post.get("request_hour_from") == "":
                del post["request_hour_from"]
            if post.get("request_hour_to") == "":
                del post["request_hour_to"]

            leave = request.env["hr.leave"].sudo().create(post)

            attachments = request.httprequest.files.getlist("attachments")
            for attachment in attachments:
                file_content = attachment.read()
                request.env["ir.attachment"].sudo().create(
                    {
                        "name": attachment.filename,
                        "datas": base64.b64encode(file_content),
                        "res_model": leave._name,
                        "res_id": leave.id,  # later replace with leave.id after record creation
                        "mimetype": attachment.content_type,
                    }
                )
            return request.redirect("/portal/leaves/my")

        return request.render(
            "devnix_hr_employee_portal.leaves_create",
            {
                "types": types,
                "hours_values": hours_values,
                # "remaining_leaves": request.env.user.employee_id.
            },
        )
