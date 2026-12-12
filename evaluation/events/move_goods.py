import frappe
@frappe.whitelist()
def move_goods(name,status):
    wo = frappe.get_doc("Work Order",name)

    phones = frappe.get_list("Smart Phone Mapping",{
            "work_order":name,
            "docstatus":1
        })
    
    stck = frappe.new_doc("Stock Entry")
    stck.company = wo.company
    stck.stock_entry_type = "Material Transfer"
    stck.from_warehouse = "Awaiting QC - PT"
    if status == "Accepted":
        stck.to_warehouse = "Finished Goods - PT"
    else:
        stck.to_warehouse = "Rejected - PT"

    for ph in phones:
        phone = frappe.get_doc("Smart Phone Mapping",ph.name)
        warehouse = frappe.db.get_value(
                    "Serial No",
                    phone.device_serial_no,
                    "warehouse"
                )
        if warehouse != "Awaiting QC - PT":
            continue

        inspections = frappe.get_list(
                    "Quality Inspection",
                    filters={
                        "custom_smart_phone_mapping": phone.name,
                        "docstatus": 1
                    },
                    fields=["status"],
                    order_by="creation desc",
                    limit_page_length=1
                )
        if not inspections or inspections[0].status != status:
            continue
                
        stck.append("items", {
                "item_code": phone.item_code,
                "qty": 1,
                "use_serial_batch_fields": 1,
                "serial_no": phone.device_serial_no,
                "batch_no": phone.batch_no
                })
    
    if not stck.items:
        frappe.throw(
            f"No {status.lower()} smartphones available for transfer"
            )
    stck.insert()
    frappe.msgprint(f"Stock Entry {stck.name} is created !")
