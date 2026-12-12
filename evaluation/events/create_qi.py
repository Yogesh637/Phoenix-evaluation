import frappe

@frappe.whitelist()
def create_qi(name):
    phones = frappe.get_list("Smart Phone Mapping",{
        "work_order":name,
        "docstatus":1
    })
    count = 0
    for ph in phones:
        phone = frappe.get_doc("Smart Phone Mapping",ph.name)
        if frappe.db.exists("Quality Inspection",{
            "item_serial_no":ph.device_serial_no,
            "docstatus":2,
        }):
            continue

        qi = frappe.new_doc("Quality Inspection")
        qi.company = ph.company
        qi.inspection_type = "In Process"
        qi.reference_type = "Stock Entry"
        qi.reference_name = phone.manufacturing_stock_entry
        qi.item_code = phone.item_code
        qi.item_serial_no = phone.device_serial_no
        qi.custom_smart_phone_mapping = phone.name
        qi.batch_no = phone.batch_no
        qi.sample_size = 1
        qi.inspected_by = frappe.session.user
        qi.insert()
        count+= 1

    frappe.msgprint(f"{count} Quality inspections created")
