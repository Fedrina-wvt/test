{
    "name": "WPS Payroll Excel Report",
    "version": "1.0",
    "author": "Husam Eldein Mustafa",
    "website": "https://wvtstaff.com",
    "category": "Human Resources",
    "summary": "Generate WPS Excel Report from Payroll",
    "depends": ["hr_payroll"],
    "data": [
        "security/ir.model.access.csv",
        "wizards/wps_report_wizard.xml",
    ],
    "application": False,
    "installable": True,
    "auto_install": False,
}
