from odoo import models, fields, api

class ImportDispatch(models.Model):
    _name = 'import.dispatch'
    _description = 'Import Dispatch'
    _rec_name = 'dispatch_number' 

    dispatch_number = fields.Char(string='Dispatch Number', required=True)

    boarding_name = fields.Char(string='Boarding Name')
    transport_document = fields.Char(string='Transport Document')

    boarding_date = fields.Date(string='Boarding Date')
    arrival_date = fields.Date(string='Arrival Date')

    state_id = fields.Many2one('import_dispatch_state', string='Dispatch State')

    _sql_constraints = [
        ('dispatch_number_uniq', 'unique (dispatch_number)', 'The dispatch number must be unique!')
    ]