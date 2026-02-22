from odoo import api, models


class MailThread(models.AbstractModel):
    _inherit = "mail.thread"

    @api.returns("mail.message", lambda value: value.id)
    def message_post(self, **kwargs):
        if self._name == "hr.leave":
            return self.env["mail.message"]
        return super(MailThread, self).message_post(**kwargs)
