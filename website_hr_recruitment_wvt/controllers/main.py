from odoo.addons.website_hr_recruitment.controllers.main import WebsiteHrRecruitment


class WebsiteHrRecruitmentInherit(WebsiteHrRecruitment):
    def extract_data(self, model, values):
        res = super().extract_data(model, values)

        # TODO
        # candidate_id = res.get("record", {}).get("candidate_id")
        # if candidate_id:
        #     candidate = request.env["hr.candidate"].sudo().browse(candidate_id)
        #     if candidate.exists() and candidate.partner_id:
        #         social_fields = [
        #             "linkedin_profile",
        #             "facebook_profile",
        #             "instagram_profile",
        #         ]
        #         updates = {
        #             field: values.get(field)
        #             for field in social_fields
        #             if values.get(field)
        #         }
        #         if updates:
        #             candidate.partner_id.sudo().write(updates)

        return res
