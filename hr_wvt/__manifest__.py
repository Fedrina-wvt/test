{
    "name": "WVT - Employees",
    "summary": """
        Employees customization for WVT
        """,
    "author": "Water Vision Technology",
    "contributors": ["Aurel"],
    "website": "https://wvtstaff.com",
    "category": "Custom",
    "icon": "/base_wvt/static/img/icon.png",
    "version": "18.0.0.0.4",
    "license": "OPL-1",
    "depends": [
        "base_wvt",
        "hr",
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/hr_employee_views.xml",
        "views/hr_work_territory_views.xml",
    ],
}
