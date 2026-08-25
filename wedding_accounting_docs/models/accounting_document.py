# -*- coding: utf-8 -*-
from odoo import api, fields, models


class WeddingAccountingDocument(models.Model):
    _name = "wedding.accounting.document"
    _description = "Бухгалтерский документ"
    _order = "doc_date desc, id desc"

    name = fields.Char(string="Название", required=True)
    doc_type = fields.Selection(
        selection=[
            ("income", "Доход"),
            ("expense", "Расход"),
            ("purchase", "Закупка"),
            ("invoice", "Счёт"),
            ("receipt", "Чек"),
            ("payment", "Подтверждение оплаты"),
            ("other", "Прочее"),
        ],
        string="Тип документа",
        required=True,
        default="other",
    )
    doc_date = fields.Date(
        string="Дата", required=True, default=fields.Date.context_today
    )
    quarter = fields.Char(
        string="Квартал", compute="_compute_quarter", store=True
    )
    amount = fields.Monetary(string="Сумма", currency_field="currency_id")
    currency_id = fields.Many2one(
        "res.currency",
        string="Валюта",
        default=lambda self: self.env.company.currency_id,
    )
    file = fields.Binary(string="Файл", attachment=True)
    file_name = fields.Char(string="Имя файла")
    note = fields.Text(string="Заметка")

    @api.depends("doc_date")
    def _compute_quarter(self):
        for rec in self:
            if rec.doc_date:
                q = (rec.doc_date.month - 1) // 3 + 1
                rec.quarter = "%s — Q%s" % (rec.doc_date.year, q)
            else:
                rec.quarter = False
