from odoo import Command, _, api, fields, models
from odoo.exceptions import UserError


class HrAttendanceInvoice(models.Model):
    _name = "hr.attendance.invoice"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(required=True)
    date_from = fields.Date(required=True)
    date_to = fields.Date(required=True)
    employee_ids = fields.Many2many("hr.employee", string="Employees")
    line_ids = fields.One2many(
        "hr.attendance.invoice.line", "attendance_id", string="Lines"
    )
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("to_invoice", "To Invoice"),
            ("invoiced", "Invoiced"),
            ("cancel", "Cancelled"),
        ],
        default="draft",
    )
    partner_id = fields.Many2one("res.partner", string="Customer")
    employee_count = fields.Integer()
    attendance_count = fields.Integer(compute="_compute_attendance_count")
    invoice_id = fields.Many2one(
        "account.move",
        string="Invoice",
        ondelete="set null",
    )
    invoice_count = fields.Integer(compute="_compute_invoice_count")

    @api.depends("line_ids")
    def _compute_attendance_count(self):
        for rec in self:
            rec.attendance_count = sum(rec.count for rec in rec.line_ids)

    @api.depends("invoice_id")
    def _compute_invoice_count(self):
        for rec in self:
            rec.invoice_count = len(rec.invoice_id)

    def action_generate(self):
        self.ensure_one()

        if not self.employee_ids:
            raise UserError(_("Please select at least one employee."))

        # Remove existing lines (regeneration-safe)
        self.line_ids.unlink()

        Attendance = self.env["hr.attendance"]
        lines = []

        for employee in self.employee_ids:
            attendance_count = Attendance.search_count(
                [
                    ("employee_id", "=", employee.id),
                    ("check_in", ">=", self.date_from),
                    ("check_in", "<=", self.date_to),
                ]
            )

            if attendance_count <= 0:
                continue

            lines.append(
                Command.create(
                    {
                        "employee_id": employee.id,
                        "count": attendance_count,
                    }
                )
            )

        if not lines:
            raise UserError(_("No attendances found for the selected period."))

        self.write(
            {
                "line_ids": lines,
                "state": "to_invoice",
            }
        )

    def action_set_draft(self):
        self.ensure_one()

        if self.invoice_id.state == "posted":
            raise UserError(
                _(
                    "You can set back to draft the record only "
                    "when the invoice is in draft state."
                )
            )
        else:
            self.invoice_id.unlink()

        self.state = "draft"

    def action_cancel(self):
        self.ensure_one()

        if self.invoice_id.state == "posted":
            raise UserError(
                _("You can cancel the record only when the invoice is in draft state.")
            )
        else:
            self.invoice_id.unlink()

        self.state = "cancel"

    def action_create_invoice(self):
        self.ensure_one()

        move_vals = self._prepare_move_vals()
        move = self.env["account.move"].create(move_vals)

        # move.action_post()

        self.write(
            {
                "state": "invoiced",
                "invoice_id": move.id,
            }
        )

        return {
            "type": "ir.actions.act_window",
            "name": _("Customer Invoice"),
            "res_model": "account.move",
            "res_id": move.id,
            "view_mode": "form",
            "target": "current",
        }

    def _prepare_move_vals(self):
        self.ensure_one()

        return {
            "move_type": "out_invoice",
            "partner_id": self.partner_id.id,
            "invoice_date": fields.Date.context_today(self),
            "invoice_origin": self.name,
            "invoice_line_ids": self._prepare_move_line_vals(),
        }

    def _prepare_move_line_vals(self):
        self.ensure_one()

        lines = []

        for line in self.line_ids:
            if line.count <= 0:
                continue

            lines.append(
                Command.create(
                    {
                        "name": self.name,
                        "quantity": self.attendance_count,
                        "price_unit": 0,
                    }
                )
            )

        if not lines:
            raise UserError(_("All attendance counts are zero."))

        return lines

    def action_view_invoice(self):
        self.ensure_one()
        invoices = self.invoice_id
        return {
            "type": "ir.actions.act_window",
            "res_model": "account.move",
            "name": _("Invoices"),
            "views": [[False, "form"]]
            if len(invoices) == 1
            else [[False, "list"], [False, "form"]],
            "context": {"create": False},
            "domain": [("id", "in", invoices.ids)],
            "res_id": invoices.id if len(invoices) == 1 else False,
        }

    def unlink(self):
        for rec in self:
            if rec.state not in ("draft", "cancel"):
                raise UserError(
                    _(
                        "You can only delete Attendance Invoices in Draft or Cancelled state."
                    )
                )
        return super().unlink()


class HrAttendanceInvoiceLine(models.Model):
    _name = "hr.attendance.invoice.line"

    name = fields.Char(related="employee_id.name")
    employee_id = fields.Many2one("hr.employee", string="Employee")
    count = fields.Integer()
    attendance_id = fields.Many2one(
        "hr.attendance.invoice", string="Attendance Invoice", ondelete="cascade"
    )
