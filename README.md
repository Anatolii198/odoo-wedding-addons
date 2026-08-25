# 👗 Odoo Wedding Business — Custom Addons

Two custom **Odoo 18** modules built for a wholesale wedding-dress business, part of an
end-to-end ERP setup (CRM → orders → invoices → catalog → accounting). Plain Python + XML,
no external dependencies.

---

## 📦 Modules

### 1. `wedding_order_stage` — production stages on sales orders
Adds a **fulfilment status bar** to every sales order:
**Ожидает → Производство → Готов → Отправлен** (Waiting → In production → Ready → Shipped).

- Extends `sale.order` with a `production_stage` selection field (statusbar widget,
  clickable, change-tracking in the chatter).
- Rendered directly in the order body so the whole lifecycle is visible at a glance.

### 2. `wedding_accounting_docs` — accounting documents by quarter
A lightweight **document register** for bookkeeping — a Community-friendly alternative to
Odoo's Enterprise *Documents* app.

- New model `wedding.accounting.document`: type (income / expense / purchase / invoice /
  receipt / payment / other), date, amount, file attachment, note.
- A **computed `quarter` field** (`YYYY — Qn`) so the list **auto-groups by quarter**.
- List + form + search views, filters, and its own app menu.

---

## 🧩 Tech

| | |
|---|---|
| Platform | Odoo 18 (Community) |
| Backend | Python (Odoo ORM) — model inheritance, computed fields |
| UI | XML views (form / list / search), statusbar widget, menus |
| Security | `ir.model.access.csv` |
| Deps | none beyond Odoo core |

## ▶️ Install

1. Copy a module folder into a directory on your Odoo `addons_path`
   (e.g. `/opt/odoo-custom-addons`) and add that path in `odoo.conf`.
2. Restart Odoo and install from **Apps** (enable developer mode → *Update Apps List*),
   or from the command line:
   ```bash
   odoo -c /etc/odoo/odoo.conf -d <db> -i wedding_order_stage,wedding_accounting_docs --stop-after-init
   ```

## 📄 License

LGPL-3 — free to use and adapt.
