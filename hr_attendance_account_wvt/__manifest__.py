{
    "name": "WVT - Attendance-Invoice",
    "summary": """
        Attendance-Invoice customization for WVT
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
        "hr_attendance",
        "account",
    ],
    "data": [
        "security/ir.model.access.csv",
        "views/hr_attendance_invoice_views.xml",
    ],
}
