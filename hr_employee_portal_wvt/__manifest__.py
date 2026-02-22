{
    "name": "WVT - HR Employee Portal",
    "summary": """
        HR Employee Portal customization for WVT
        """,
    "author": "Water Vision Technology",
    "contributors": ["Aurel"],
    "website": "https://wvtstaff.com",
    "category": "Custom",
    "icon": "/base_wvt/static/img/icon.png",
    "version": "18.0.0.0.3",
    "license": "OPL-1",
    "depends": [
        "base_wvt",
        "devnix_hr_employee_portal",
    ],
    "assets": {
        "web.assets_frontend": [
            "/hr_employee_portal_wvt/static/src/js/leave.js",
        ]
    },
    "data": [
        "views/res_user_views.xml",
        "templates/sidebar_menu.xml",
        "templates/leaves/create.xml",
        "templates/payroll/my.xml",
    ],
}
