{
    "name": "WVT - Online Jobs",
    "summary": """
        Online Jobs customization for WVT
        """,
    "author": "Water Vision Technology",
    "contributors": ["Aurel"],
    "website": "https://wvtstaff.com",
    "category": "Custom",
    "icon": "/base_wvt/static/img/icon.png",
    "version": "18.0.0.0.1",
    "license": "OPL-1",
    "depends": [
        "base_wvt",
        "website_hr_recruitment",
    ],
    "data": [
        "data/ir_model_fields.xml",
        "views/res_partner_views.xml",
        "views/hr_candidate_views.xml",
        "views/hr_applicant_views.xml",
        "views/website_hr_recruitment_apply.xml",
    ],
}
