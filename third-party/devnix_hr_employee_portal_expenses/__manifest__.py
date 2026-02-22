# __manifest__.py
{
    'name': 'HR Employee Portal Expenses',
    'summary': 'HR Employee Portal Expenses',
    "category": "hr",
    "author": "Devnix Solutions",
    "website": "https://devnix.solutions",
    "support": "info@devnix.solutions",
    'version': '19.0.1.0.0',
    'depends': ['base', 'hr', 'web', 'devnix_hr_employee_portal','hr_expense'],
    "images": ['static/description/Banner.png'],
    "price": 50,
    "currency": "USD",
    'assets': {
        'web.assets_frontend': [
            '/devnix_hr_employee_portal_expenses/static/src/css/custom.css',
        ]
    },
    'data': [
        'templates/expenses/all.xml',
        'templates/expenses/my.xml',
        'templates/expenses/create.xml',
        'templates/expenses/details.xml',
        'templates/sidebar_menu.xml',
        'views/hr.xml',
    ],
    'license': 'OPL-1',
}
