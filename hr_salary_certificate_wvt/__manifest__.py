{
    "name": "WVT - HR Salary Certificate",
    "summary": "HR Salary Certificate - WVT",
    "description": """
        HR Salary Certificate - WVT
    """,
    "author": "Water Vision Technology",
    "contributors": ["Aurel", "Husam Mustafa"],
    "website": "https://wvtstaff.com",
    "category": "Custom",
    "license": "OPL-1",
    "version": "19.0.0.0.0",
    "depends": ["hr_salary_certificate", "hr_payroll"],
    "data": [
        "security/ir.model.access.csv",
        "data/ir_sequence.xml",
        "data/ir_model_access.xml",
        "data/ir_ui_menu.xml",
        "views/salary_certificate_views.xml",
        "views/hr_contract_views.xml",
        "reports/report_salary_certificate.xml",
    ],
    "demo": [],
}
