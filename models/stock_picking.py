from odoo import models, fields, api, _
from odoo.exceptions import ValidationError

class StockPicking(models.Model):
    _inherit = 'stock.picking'

    # Definimos los campos. 
    # No usamos required=True en el campo para evitar errores en creación automática.
    packages_count = fields.Float(string='Packages Count', default=0.0)
    delivery_weight = fields.Float(string='Delivery Weight', default=0.0)

    @api.constrains('packages_count', 'delivery_weight', 'state')
    def _check_required_fields(self):
        """Valida que los campos tengan valor antes de validar el picking."""
        for picking in self:
            # Validamos solo cuando el picking se intenta pasar a 'done' (Hecho)
            # o si ya está en proceso de validación.
            if picking.state == 'done':
                if picking.packages_count <= 0:
                    raise ValidationError(_("The field 'Packages Count' is required to validate the transfer."))
                if picking.delivery_weight <= 0:
                    raise ValidationError(_("The field 'Delivery Weight' is required to validate the transfer."))

    def _action_done(self):
        """
        Sobrescribimos el método que se ejecuta al validar el picking 
        para propagar los valores al siguiente en la cadena.
        """
        res = super()._action_done()
        
        for picking in self:
            # Buscamos pickings destino encadenados
            # Relación: picking -> moves -> destination moves -> destination picking
            next_pickings = picking.move_ids.move_dest_ids.picking_id
            
            if next_pickings:
                # Escribimos los valores en los pickings encontrados
                next_pickings.write({
                    'packages_count': picking.packages_count,
                    'delivery_weight': picking.delivery_weight,
                })
                
        return res