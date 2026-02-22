from odoo import _, api, fields, models


class HrIncident(models.Model):
    _name = "hr.incident"
    _inherit = ["mail.thread", "mail.activity.mixin"]
    _description = "Incident/Accident"
    _order = "name desc"

    def _default_employee(self):
        return self.env.user.employee_id

    name = fields.Char()
    employee_id = fields.Many2one(
        "hr.employee",
        string="Employee",
        default=_default_employee,
        required=True,
        ondelete="cascade",
        index=True,
    )
    type = fields.Selection(
        [
            ("incident", "Incident"),
            ("accident", "Accident"),
        ],
        default="incident",
        required=True,
    )

    date = fields.Datetime(required=True)
    location = fields.Char(required=True)
    company_id = fields.Many2one(
        "res.company",
        string="Company",
        index=True,
        default=lambda self: self.env.company,
    )
    description = fields.Text(required=True)
    injuries = fields.Text()
    is_police_report = fields.Boolean(string="Police Report Filed")
    actions = fields.Text(
        string="Actions Taken",
        help="e.g., first aid, vehicle secured, emergency contacted",
    )
    state = fields.Selection(
        [
            ("draft", "Draft"),
            ("validate", "Validated"),
            ("in_progress", "In-Progress"),
            ("done", "Done"),
            ("cancel", "Cancelled"),
        ],
        default="draft",
        tracking=True,
        string="State",
        help="Record state",
    )
    parties_ids = fields.One2many(
        "hr.incident.parties", "incident_id", string="Other Parties"
    )

    @api.model_create_multi
    def create(self, vals):
        for val in vals:
            if val.get("name", _("New")) == _("New"):
                val["name"] = self.env["ir.sequence"].next_by_code("hr.incident") or _(
                    "New"
                )
        return super(HrIncident, self).create(vals)

    def action_validate(self):
        for rec in self:
            rec.state = "validate"

    def action_cancel(self):
        for rec in self:
            rec.state = "cancel"

    def action_progress(self):
        for rec in self:
            rec.state = "in_progress"

    def action_done(self):
        for rec in self:
            rec.state = "done"

    def action_draft(self):
        for rec in self:
            rec.state = "draft"


class HrIncidentParties(models.Model):
    _name = "hr.incident.parties"
    _description = "Incident Parties"

    name = fields.Char(required=True)
    mobile = fields.Char(required=True)
    address = fields.Char(required=True)
    incident_id = fields.Many2one("hr.incident", ondelete="cascade", string="Incident")
