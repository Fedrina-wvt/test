import base64
import logging

from odoo import http
from odoo.http import request

from odoo.addons.devnix_hr_employee_portal_expenses.controllers.main import HrPortal

_logger = logging.getLogger(__name__)


class ExpensePortal(HrPortal):
    @http.route(
        ["/portal/expenses/create"],
        type="http",
        auth="user",
        cors="*",
        csrf=False,
        website=True,
    )
    def hr_portal_expenses_create(self, **post):
        categories = (
            request.env["product.product"]
            .sudo()
            .search(
                [
                    ("can_be_expensed", "=", True),
                    ("type", "=", "service"),
                    ("company_id", "in", [request.env.company.id, False]),
                ]
            )
        )
        taxes = (
            request.env["account.tax"]
            .sudo()
            .search(
                [
                    ("type_tax_use", "=", "purchase"),
                    ("company_id", "in", [request.env.company.id, False]),
                ]
            )
        )
        TypeField = request.env["hr.expense"]._fields["payment_method"]
        methods = TypeField.selection  # gives you list of tuples

        if post:
            post["product_id"] = int(post["product_id"])
            tax_ids_str = request.httprequest.form.getlist("tax_ids")
            post["tax_ids"] = [int(tax) for tax in tax_ids_str if tax != ""]

            attachment = False
            if post.get("attach_receipt", False):
                attachments = request.env["ir.attachment"]
                name = post.get("attach_receipt").filename
                file = post.get("attach_receipt")
                attachment = file.read()
                attachment = attachments.sudo().create(
                    {
                        "name": name,
                        "res_name": name,
                        "type": "binary",
                        "datas": base64.b64encode(attachment),
                    }
                )

            del post["attach_receipt"]
            expense = request.env["hr.expense"].sudo().create(post)
            if attachment:
                attachment.write(
                    {
                        "res_model": "hr.expense",
                        "res_id": expense.id,
                    }
                )
            return request.redirect("/portal/expenses/my")
        return request.render(
            "devnix_hr_employee_portal_expenses.expenses_create",
            {"categories": categories, "taxes": taxes, "methods": methods},
        )
