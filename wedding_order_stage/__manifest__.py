{
    "name": "Стадии выполнения заказа",
    "version": "18.0.1.0.0",
    "summary": "Кастомные стадии заказа: Ожидает → Производство → Готов → Отправлен",
    "description": """
Добавляет к заказам на продажу статусную полоску выполнения
(Ожидает → Производство → Готов → Отправлен) — для бизнеса по пошиву и
оптовой продаже свадебных платьев. Стадию можно менять кликом прямо в заказе,
изменения фиксируются в истории (chatter).
""",
    "author": "Anatolii Ponomarenko",
    "website": "https://github.com/Anatolii198",
    "category": "Sales",
    "depends": ["sale"],
    "data": ["views/sale_order_views.xml"],
    "license": "LGPL-3",
    "installable": True,
    "application": False,
}
