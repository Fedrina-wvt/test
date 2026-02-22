{
    "name": "WVT - Maintenance - Stock",
    "summary": """
        Maintenance - Stock customization for WVT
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
        "maintenance",
        "stock",
    ],
    "data": [
        "views/res_config_settings_views.xml",
        "views/maintenance_equipment_views.xml",
        "views/stock_picking_views.xml",
    ],
    "post_init_hook": "post_init_hook",
}
