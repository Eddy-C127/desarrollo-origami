from odoo import models, fields, api

class AccountMove(models.Model):
    _inherit = 'account.move'

    # ── Despacho de Importación ──────────────────────────────────────────────
    import_dispatch_id = fields.Many2one(
        'import.dispatch',
        string='Import Dispatch',
        copy=False
    )
    import_dispatch_number = fields.Char(
        related='import_dispatch_id.dispatch_number',
        string='Dispatch Number',
        readonly=True
    )

    import_boarding_name = fields.Char(
        related='import_dispatch_id.boarding_name',
        string='Boarding Name',
        readonly=True
    )

    import_transport_document = fields.Char(
        related='import_dispatch_id.transport_document',
        string='Transport Document',
        readonly=True
    )
    import_boarding_date = fields.Date(
        related='import_dispatch_id.boarding_date',
        string='Boarding Date',
        readonly=True
    )
    import_arrival_date = fields.Date(
        related='import_dispatch_id.arrival_date',
        string='Arrival Date',
        readonly=True
    )
    import_state_name = fields.Char(
        related='import_dispatch_id.state_id.name',
        string='Dispatch State',
        readonly=True,
        store=True
    )

    # ── Orden de Compra (computado desde líneas, la única forma confiable) ───
    purchase_order_id = fields.Many2one(
        'purchase.order',
        string='Purchase Order',
        compute='_compute_purchase_order_id',
        store=True,
    )
    is_comex = fields.Boolean(
        related='purchase_order_id.is_comex',
        string='Is COMEX',
        store=True,
        readonly=True
    )

    import_partner_id = fields.Many2one(
        'res.partner',
        related='purchase_order_id.partner_id',
        string='PO Vendor',
        readonly=True
    )

    # ── Último remito validado ───────────────────────────────────────────────
    last_picking_id = fields.Many2one(
        'stock.picking',
        string='Receipt Order',
        compute='_compute_last_picking_id',
        store=True,
    )
    import_picking_date_done = fields.Datetime(
        related='last_picking_id.date_done',
        string='Receipt Date',
        readonly=True
    )
    import_picking_location = fields.Many2one(
        'stock.location',
        related='last_picking_id.location_dest_id',
        string='Incoming Location',
        readonly=True
    )
    import_picking_packages = fields.Float(
        related='last_picking_id.packages_count',
        string='Packages Count',
        readonly=True
    )
    import_picking_weight = fields.Float(
        related='last_picking_id.delivery_weight',
        string='Delivery Weight',
        readonly=True
    )

    @api.depends('invoice_line_ids.purchase_line_id')
    def _compute_purchase_order_id(self):
        for move in self:
            orders = move.invoice_line_ids.mapped('purchase_line_id.order_id')
            move.purchase_order_id = orders[:1] if orders else False

    @api.depends('purchase_order_id', 'purchase_order_id.picking_ids.state', 'purchase_order_id.picking_ids.date_done')
    def _compute_last_picking_id(self):
        for move in self:
            if move.purchase_order_id:
                last = move.purchase_order_id.picking_ids.filtered(
                    lambda p: p.state == 'done'
                ).sorted('date_done', reverse=True)[:1]
                move.last_picking_id = last or False
            else:
                move.last_picking_id = False