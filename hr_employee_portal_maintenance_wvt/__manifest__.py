{
    "name": "WVT - HR Employee Portal Maintenance",
    "summary": """
        HR Employee Portal Maintenance customization for WVT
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
        "maintenance",
        "hr_employee_portal_wvt",
    ],
    "data": [
        "templates/maintenance/my.xml",
        "templates/maintenance/create.xml",
        "templates/sidebar_menu.xml",
        "views/res_user_views.xml",
    ],
}
