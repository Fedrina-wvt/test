{
    "name": "WVT - Incident / Accident",
    "summary": """
        Incident / Accident customization for WVT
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
        "hr",
    ],
    "data": [
        "security/ir.model.access.csv",
        "data/ir_sequence.xml",
        "views/hr_incident_views.xml",
    ],
}
