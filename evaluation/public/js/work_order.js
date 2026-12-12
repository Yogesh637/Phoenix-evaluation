frappe.ui.form.on("Work Order", {
    refresh(frm) {
        frm.add_custom_button("View Mapping", () => {
            frappe.set_route("List", "Smart Phone Mapping", { "work_order": frm.doc.name })
        }, "Phoenix"),
            frm.add_custom_button("Create Qi", () => {
                frappe.call({
                    method: 'evaluation.events.create_qi.create_qi',
                    args: {
                        "name": frm.doc.name
                    }
                })  
            }, "Phoenix"),
            frm.add_custom_button("Move Accepted Phones", () => {
                frappe.call({
                    method: 'evaluation.events.move_goods.move_goods',
                    args: {
                        "name": frm.doc.name,
                        "status": "Accepted"
                    }
                })
            }, "Phoenix"),
            frm.add_custom_button("Move Rejected Phones", () => {
                frappe.call({
                    method: 'evaluation.events.move_goods.move_goods',
                    args: {
                        "name": frm.doc.name,
                        "status": "Rejected"
                    }
                })
            }, "Phoenix");
    }
})