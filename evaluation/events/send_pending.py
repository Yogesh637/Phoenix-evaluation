import frappe

@frappe.whitelist()
def send_pending(method=None):
    qi = frappe.get_list(
        "Quality Inspection",
        filters={"docstatus": 1},
        fields=["name"]
    )
    count = len(qi)
    p_list = []
    for ins in qi:
        p_list.append(ins.name)

    frappe.sendmail(
        recipients=["23csb63@karpagamtech.ac.in"],
        subject="Pending Quality Inspections",
        message=f"Total pending QCs: {count}\nList: {p_list}"
    )   