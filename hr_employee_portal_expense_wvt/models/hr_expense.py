from odoo import fields, models


class HrExpense(models.Model):
    _inherit = "hr.expense"

    payment_method = fields.Selection(
        [
            ("cash", "Cash"),
            ("company_debit", "Company Debit"),
            ("personal_debit", "Personal Debit"),
            ("personal_credit", "Personal Credit"),
            ("others", "Others"),
        ]
    )
