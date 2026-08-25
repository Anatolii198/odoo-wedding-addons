{
    "name": "Бухгалтерские документы по кварталам",
    "version": "18.0.1.0.0",
    "summary": "Реестр документов (доходы/расходы/закупки/чеки/оплаты) с разбивкой по кварталам",
    "description": """
Хранение и учёт бухгалтерских документов с автоматической разбивкой по кварталам
и удобным доступом (например, для бухгалтера). Community-аналог приложения
Documents (которое доступно только в Odoo Enterprise).
""",
    "author": "Anatolii Ponomarenko",
    "website": "https://github.com/Anatolii198",
    "category": "Accounting",
    "depends": ["base"],
    "data": [
        "security/ir.model.access.csv",
        "views/accounting_document_views.xml",
    ],
    "license": "LGPL-3",
    "installable": True,
    "application": True,
}
