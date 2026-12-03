import frappe
from frappe import _
from frappe.model.document import Document


class AssemblyDismantlingRegister(Document):
	def validate(self):
		if self.qty_to_dismantle <= 0:
			frappe.throw(_("Qty to Dismantle must be greater than zero."))

		if not self.items:
			frappe.throw(_("At least one dismantled item row is required."))

		for row in self.items:
			if row.qty <= 0:
				frappe.throw(_("Row #{0}: Qty must be greater than zero.").format(row.idx))
			if row.disposition == "Scrap" and not (row.scrap_reason or "").strip():
				frappe.throw(
					_("Row #{0}: Scrap Reason is mandatory when Disposition is Scrap.").format(row.idx)
				)

	def on_submit(self):
		se = frappe.new_doc("Stock Entry")
		se.stock_entry_type = "Repack"
		se.posting_date = self.posting_date

		se.append(
			"items",
			{
				"item_code": self.source_assembly,
				"s_warehouse": self.source_warehouse,
				"qty": self.qty_to_dismantle,
				"batch_no": self.batch_no,
			},
		)

		for row in self.items:
			se.append(
				"items",
				{
					"item_code": row.item_code,
					"t_warehouse": row.target_warehouse,
					"qty": row.qty,
					"basic_rate": row.valuation_rate or 0,
				},
			)

		se.insert(ignore_permissions=True)
		se.submit()
		self.db_set("stock_entry", se.name)

	def on_cancel(self):
		if self.stock_entry:
			se = frappe.get_doc("Stock Entry", self.stock_entry)
			if se.docstatus == 1:
				se.cancel()
