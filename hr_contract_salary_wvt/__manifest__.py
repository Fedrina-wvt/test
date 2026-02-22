{
    "name": "WVT - Salary Configurator",
    "summary": """
        Salary Configurator customization for WVT
        """,
    "author": "Water Vision Technology",
    "contributors": ["Aurel"],
    "website": "https://wvtstaff.com",
    "category": "Custom",
    "icon": "/base_wvt/static/img/icon.png",
    "version": "18.0.0.0.8",
    "license": "OPL-1",
    "depends": [
        "base_wvt",
        "hr_contract_salary",
        "hr_hourly_cost",
    ],
    "data": [
        "data/hr_contract_salary_personal_info_type_data.xml",
        "data/hr_contract_salary_personal_info_data.xml",
        "data/hr_contract_salary_personal_info_data_remove.xml",
        "views/hr_contract_views.xml",
        "views/hr_employee_views.xml",
    ],
}
