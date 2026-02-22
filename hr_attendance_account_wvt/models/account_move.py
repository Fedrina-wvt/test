from odoo import models


class AccountMove(models.Model):
    _inherit = "account.move"

    def unlink(self):
        attendance_invoices = self.env["hr.attendance.invoice"].search(
            [("invoice_id", "in", self.ids)]
        )

        res = super().unlink()

        if attendance_invoices:
            attendance_invoices.write(
                {
                    "state": "to_invoice",
                    "invoice_id": False,
                }
            )

        return res
