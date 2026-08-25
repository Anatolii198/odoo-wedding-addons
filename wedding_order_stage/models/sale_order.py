# -*- coding: utf-8 -*-
from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    production_stage = fields.Selection(
        selection=[
            ("waiting", "Ожидает"),
            ("production", "Производство"),
            ("ready", "Готов"),
            ("shipped", "Отправлен"),
        ],
        string="Стадия выполнения",
        default="waiting",
        tracking=True,
        copy=False,
        help="Стадия изготовления и отгрузки заказа.",
    )
