import frappe

def get_qc_status(item_code):
    return frappe.db.get_value(
        "Quality Inspection",
        {"item_code": item_code, "docstatus": 1},
        "status"
    ) or "Not Available"