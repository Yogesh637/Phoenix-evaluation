frappe.ui.form.on("Smart Phone Mapping", {
    refresh(frm) {
        if (!frm.is_new() && frm.doc.docstatus == 0) {  
            frm.add_custom_button("Scan Qr Code", () => {
                new frappe.ui.Scanner({
                    dialog: true,
                    multiple: false,
                    on_scan(data) {
                        frm.call("process_qr", { "qr_data": data.decodedText })
                            .then(r => {
                                if (r.message) {
                                    frappe.msgprint(r.message)
                                }
                            })
                    }
                });

            })
        }
    }
})