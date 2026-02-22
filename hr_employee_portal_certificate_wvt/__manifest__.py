{
    "name": "WVT - HR Employee Portal Certificate",
    "summary": """
        HR Employee Portal Certificate customization for WVT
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
        "hr_salary_certificate_wvt",
        "hr_employee_portal_wvt",
    ],
    "data": [
        "templates/certificate/my.xml",
        "templates/certificate/create.xml",
        "templates/sidebar_menu.xml",
        "views/res_user_views.xml",
    ],
}
