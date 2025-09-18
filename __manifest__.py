{
    'name':'Real Estate',
    'author':'Sohaila Fetiany',
    'version':'17.0.0.1.0',
    'license': 'LGPL-3',
    'depends':['base','sale','account','mail','contacts'],
    'data':[
        'security/ir.model.access.csv',

        'views/property_views.xml',
        'views/res_partner.xml',
        'views/estate_types.xml',
        'views/owners_view.xml',
        'views/estate_tags.xml',
        'views/estate_menus.xml',
        'reports/property_report.xml',





    ],

    'assets': {
        'web.assets_backend':['real_estate\static\src\css\property.css']
    },
    'application':True,
    'installable': True,


}