from odoo import models, fields, api

class ImportDispatchState(models.Model):

    _name = 'import_dispatch_state'
    _description = 'Import Dispatch State'
    _rec_name = 'name'

    name = fields.Char(string='State', required=True, unique=True)

    _sql_constraints = [
        ('name_uniq', 'unique (name)', 'The state name must be unique!')
    ]