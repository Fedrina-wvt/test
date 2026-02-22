from odoo import _, api, fields, models


class SalaryCertificate(models.Model):
    _name = "salary.certificate.master"
    _description = "Salary Certificate"
    _inherit = ["salary.certificate.master", "mail.thread", "mail.activity.mixin"]
    _order = "issued_date desc"

    name = fields.Char(
        string="Reference",
        required=True,
        copy=False,
        readonly=True,
        default=lambda self: _("New"),
    )

    type = fields.Selection(
        [
            ("salary_cert", "Salary Certificate"),
            ("salary_transfer", "Salary Transfer Certificate (NBO)"),
        ],
        default="salary_cert",
    )
    is_admin = fields.Boolean("Admin Staff?")

    @api.model_create_multi
    def create(self, vals):
        for val in vals:
            if val.get("name", _("New")) == _("New"):
                val["name"] = self.env["ir.sequence"].next_by_code(
                    "salary.certificate.master"
                ) or _("New")
        return super(SalaryCertificate, self).create(vals)

    state = fields.Selection(
        string="Status",
        selection=[
            ("draft", "Draft"),
            ("done", "Done"),
            ("cancel", "Cancelled"),
        ],
        default="draft",
        tracking=True,
        required=False,
    )

    contract_id = fields.Many2one(
        comodel_name="hr.contract",
        string="Current Contract",
        related="empl_id.contract_id",
        store=True,
    )
    country_id = fields.Many2one(
        comodel_name="res.country",
        related="empl_id.country_id",
        store=True,
        string="Country",
    )
    currency_id = fields.Many2one(
        "res.currency", string="Currency", related="contract_id.currency_id", store=True
    )
    nationality = fields.Char(string="Nationality", required=True)
    salary = fields.Float(string="Salary", compute="_get_emp_salary", store=True)
    date_of_joining = fields.Date(
        string="Date of Joining", related="contract_id.date_start", store=True
    )

    @api.depends("contract_id")
    def _get_emp_salary(self):
        for rec in self:
            if rec.contract_id:
                rec.salary = rec.contract_id.wage
            else:
                rec.salary = 0.0

    @api.onchange("empl_id")
    def _onchange_empl_id(self):
        self.director_id = self.empl_id.parent_id.id

    def action_mark_done(self):
        for rec in self:
            rec.state = "done"

    def action_cancel(self):
        for rec in self:
            rec.state = "cancel"

    def action_reset_to_draft(self):
        for rec in self:
            rec.state = "draft"
