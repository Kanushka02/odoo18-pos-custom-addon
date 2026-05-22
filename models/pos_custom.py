from odoo import api, fields, models


class PosCustom(models.Model):
    _inherit = 'pos.order'
