{
    "name": "WVT - HR Employee Portal - Expenses",
    "summary": """
        HR Employee Portal - Expenses customization for WVT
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
        "hr_employee_portal_wvt",
        "devnix_hr_employee_portal_expenses",
    ],
    "data": [
        "views/res_user_views.xml",
        "views/hr_expense_views.xml",
        "templates/sidebar_menu.xml",
        "templates/expenses/create.xml",
    ],
}
