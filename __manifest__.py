{
    "name" : "Pos Custom" ,
    "author" : "cygnus one" ,
    "license" : "LGPL-3" ,
    "version" : "18.0.1.0" ,
    "depends": ['point_of_sale'],
    "assets": {
        'point_of_sale._assets_pos': [
            'pos_custom/static/src/xml/hide_customer_button.xml',
            'pos_custom/static/src/xml/hide_payment_types.xml',
        ],
    },
    'installable': True,
}
