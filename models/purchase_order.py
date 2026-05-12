from odoo import models, fields

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    is_comex = fields.Boolean(string='Is COMEX', default=False)