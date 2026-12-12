// Copyright (c) 2026, yogi and contributors
// For license information, please see license.txt

frappe.query_reports["Phone Analysis"] = {
	filters: [
		{
			fieldname: "item_code",
			label: "Item",
			fieldtype: "Link",
			options: "Item"
		},
		{
			fieldname: "batch_no",
			label: "Batch",
			fieldtype: "Link",
			options: "Batch"
		}
	]
};
