# -*- coding: utf-8 -*-
{
    'name': "Personalización en Facturas de Cliente y Proveedores",
    'summary': """
        Personalización de Facturas de Cliente y Proveedores para agregar campos y restricciones
       """,
    'description': """
        Módulo de personalización de Facturas de Cliente y Proveedores que agrega campos adicionales y restricciones específicas para cumplir con los requisitos del negocio.
    """,
    'author': "Origami Software",
    'website': "https://www.origami-soft.com",
    'category': 'Stock/Inventory',
    'version': '18.0.1.0.2',
    'depends': [
        'base',
        'account',
        'purchase',
        'sale',
    ],
    
    'data': [
        'security/ir.model.access.csv',
        'views/import_dispatch_views.xml',
        'views/import_dispatch_state_views.xml',
        'views/stock_picking_views.xml',
        'views/purchase_order_views.xml',
        'views/account_move_views.xml',
        'views/menuitems.xml',
        
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}