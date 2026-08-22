# -*- coding: utf-8 -*-
{
    # =========================================================================
    # CAMBIAR EN CADA MÓDULO NUEVO (bloque 1)
    # =========================================================================
    'name': 'ACH - Second Salesman',
    'summary': 'Add a second salesperson to sales orders and show it on the quote/order report',
    'version': '16.0.1.0.0',
    'category': 'Sales',

    # =========================================================================
    # FIJO PARA TODOS LOS MÓDULOS DE ACH ALCHEMICAL CODE — NO TOCAR
    # =========================================================================
    'author': 'ACH Alchemical Code',
    'website': 'https://apps.odoo.com/apps/modules/browse?author=ACH%20Alchemical%20Code',
    'support': 'mikealquimia@gmail.com',
    'license': 'OPL-1',

    'price': 9.00,
    'currency': 'USD',
    'images': ['static/description/banner.png'],

    # =========================================================================
    # CAMBIAR EN CADA MÓDULO NUEVO (bloque 2)
    # =========================================================================
    'depends': [
        'sale_management',
    ],
    'data': [
        'views/sale_order.xml',
        'report/sale_order_document.xml',
    ],
    'demo': [],
    'assets': {},

    # =========================================================================
    # FIJO — NO TOCAR
    # =========================================================================
    'installable': True,
    'application': False,
    'auto_install': False,
}
