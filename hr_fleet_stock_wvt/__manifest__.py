{
    "name": "WVT - Fleet - Stock",
    "summary": """
        Fleet - Stock customization for WVT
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
        "hr_fleet",
        "stock",
    ],
    "data": [
        "data/ir_actions_server.xml",
        "views/fleet_vehicle_views.xml",
        "views/stock_picking_views.xml",
    ],
    "post_init_hook": "post_init_hook",
}
