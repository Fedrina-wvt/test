{
    "name": "WVT - HR Employee Portal Incident",
    "summary": """
        HR Employee Portal Incident customization for WVT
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
        "hr_incident_wvt",
        "hr_employee_portal_wvt",
    ],
    "data": [
        "templates/incident/my.xml",
        "templates/incident/create.xml",
        "templates/sidebar_menu.xml",
        "views/res_user_views.xml",
    ],
    "assets": {
        "web.assets_frontend": [
            "hr_employee_portal_incident_wvt/static/src/js/incident_parties.js",
        ],
    },
}
