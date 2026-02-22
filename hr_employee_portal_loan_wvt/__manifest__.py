{
    "name": "WVT - HR Employee Portal Loan",
    "summary": """
        HR Employee Portal Loan customization for WVT
        """,
    "author": "Water Vision Technology",
    "contributors": ["Aurel"],
    "website": "https://wvtstaff.com",
    "category": "Custom",
    "icon": "/base_wvt/static/img/icon.png",
    "version": "18.0.0.0.0",
    "license": "OPL-1",
    "depends": [
        "base_wvt",
        "ent_ohrms_loan",
        "hr_employee_portal_wvt",
    ],
    "data": [
        "templates/loan/my.xml",
        "templates/loan/create.xml",
        "templates/sidebar_menu.xml",
        "views/res_user_views.xml",
    ],
}
