{
    'name': 'Equipment Management System',
    'version': '1.0',
    'category': 'Human Resources',
    'summary': 'Management and tracking of equipment assigned to employees',
    'description': """
The Equipment Management System is a comprehensive Odoo 17 module designed to replace manual spreadsheet tracking of computing devices, 
tools, phones, and accessories. It provides HR and IT departments with a robust interface to manage thousands of equipment records, track assignments to employees, 
handle maintenance statuses, and log assignment history natively within Odoo.
    """,
    'author': 'Heffaf Mohamed Hicham',
    'depends': ['base', 'hr'],
    'data': [
        'security/equipment_security.xml',
        'security/ir.model.access.csv',
        'views/equipment_views.xml',
        'views/equipment_assignment_views.xml',
        'views/hr_employee_views.xml',
        'views/menu_views.xml',
    ],
    'images': [
        'static/description/icon.png',
    ],
    'installable': True,
    'application': True,
    'auto_install': False,
    'license': 'LGPL-3',
}
