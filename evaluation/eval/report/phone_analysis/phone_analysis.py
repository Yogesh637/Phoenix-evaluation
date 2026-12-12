# Copyright (c) 2026, yogi and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters: dict | None = None):
	"""Return columns and data for the report.

	This is the main entry point for the report. It accepts the filters as a
	dictionary and should return columns and data. It is called by the framework
	every time the report is refreshed or a filter is updated.
	"""
	columns = get_columns()
	data = get_data(filters or {})

	return columns, data


def get_columns() -> list[dict]:
	"""Return columns for the report.

	One field definition per column, just like a DocType field definition.
	"""
	return [
		{
			"label": "Batch",
			"fieldname": "column_1",
			"fieldtype": "Link",
			"options":"Batch",
			"width":220
		},
		{
			"label": "Item",
			"fieldname": "column_2",
			"fieldtype": "Link",
			"options":"Item",
			"width":220
		},
		{
			"label": "Manufactured",
			"fieldname": "column_3",
			"fieldtype": "Int",
			"width":100
		},
		{
			"label": "Accepted",
			"fieldname": "column_4",
			"fieldtype": "Int",
			"width":100
		},
		{
			"label": "Rejected",
			"fieldname": "column_5",
			"fieldtype": "Int",
			"width":100
		},
		{
			"label": "Pending",
			"fieldname": "column_6",
			"fieldtype": "Int",
			"width":100
		},
		{
			"label": "Yield",
			"fieldname": "column_7",
			"fieldtype": "Percent",
			"width":100
		},

	]


def get_data(filters):
	batches = {}

	for phone in get_phones(filters):
		key = (phone.batch_no, phone.item_code)
		if key not in batches:
			batches[key] = {
				"manufactured": 0,
				"accepted": 0,
				"rejected": 0,
				"pending": 0,
			}

		counts = batches[key]
		counts["manufactured"] += 1

		status = get_latest_inspection_status(phone.name)
		if status == "Accepted":
			counts["accepted"] += 1
		elif status == "Rejected":
			counts["rejected"] += 1
		else:
			counts["pending"] += 1

	data = []
	for (batch_no, item_code), counts in batches.items():
		yield_percent = counts["accepted"] / counts["manufactured"] * 100
		data.append([
			batch_no,
			item_code,
			counts["manufactured"],
			counts["accepted"],
			counts["rejected"],
			counts["pending"],
			yield_percent,
		])

	return data


def get_phones(filters):
	conditions = {"docstatus": ["!=", 2]}

	if filters.get("item_code"):
		conditions["item_code"] = filters["item_code"]

	if filters.get("batch_no"):
		conditions["batch_no"] = filters["batch_no"]

	return frappe.get_list(
		"Smart Phone Mapping",
		filters=conditions,
		fields=["name", "item_code", "batch_no"],
		limit_page_length=0,
	)


def get_latest_inspection_status(phone_name):
	inspections = frappe.get_list(
		"Quality Inspection",
		filters={"custom_smart_phone_mapping": phone_name, "docstatus": 1},
		fields=["status"],
		order_by="creation desc",
		limit_page_length=1,
	)

	if inspections:
		return inspections[0].status

	return None
