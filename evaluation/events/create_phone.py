import frappe

def create_phone(doc, method=None):
    doc.reload()
    if doc.purpose != "Manufacture":
        return

    for row in doc.items:
        if not row.is_finished_item:
            continue

        if not frappe.db.get_value("Item", row.item_code, "custom_is_smartphone"):
            continue

        if not row.serial_and_batch_bundle:
            continue

        bundle = frappe.get_doc(
            "Serial and Batch Bundle",
            row.serial_and_batch_bundle
        )

        for entry in bundle.entries:
            if not entry.serial_no:
                continue

            if frappe.db.exists("Smart Phone Mapping", {"device_serial_no": entry.serial_no}):
                continue

            mapping = frappe.new_doc("Smart Phone Mapping")

            mapping.device_serial_no = entry.serial_no
            mapping.item_code = row.item_code
            mapping.company = doc.company
            mapping.batch_no = entry.batch_no
            mapping.manufacturing_date = doc.posting_date
            mapping.work_order = doc.work_order
            mapping.bom = doc.bom_no
            mapping.manufacturing_stock_entry = doc.name
    
            mapping.insert(ignore_permissions=True)