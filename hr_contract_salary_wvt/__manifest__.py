{
    "name": "WVT - Salary Configurator",
    "summary": """
        Salary Configurator customization for WVT
        """,
    "author": "Water Vision Technology",
    "contributors": ["Aurel"],
    "website": "https://wvtstaff.com",
    "category": "Custom",
    "version": "19.0.0.0.0",
    "license": "OPL-1",
    "depends": [
        "base_wvt",
        "hr_contract_salary",
        "hr_hourly_cost",
    ],
    "data": [
        "data/hr_contract_salary_personal_info_type_data.xml",
        # "data/hr_contract_salary_personal_info_data.xml", #TODO
        "data/hr_contract_salary_personal_info_data_remove.xml",
        "views/hr_employee_views.xml",
    ],
}
