import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime

class SmartPhoneMapping(Document):

    def validate(self):
        self.validate_imei()
        self.validate_components()

    def before_submit(self):
        if not self.imei_1 or not self.imei_2:
            frappe.throw("Both Imei nos is required!")

        if not self.installed_components:
            frappe.thow("Components must be populated!")

    def validate_imei(self):
        if not self.imei_1:
            return
        if self.imei_1 == self.imei_2:
            frappe.throw("Imei nos should be unique!")

        for imei in [self.imei_2,self.imei_1]:
            if not imei:
                continue

            if len(imei) != 15 or imei.isdigit():
                frappe.throw("Invalid Imei number!")
            for field in "imei_1","imei_2":
                if frappe.db.exists("Smart Phone Mapping",{
                    field:imei,
                    "name":["!=",self.name],
                    "docstatus":["!=",2],
                }):
                    frappe.throw("Imei already registered!")
            
    def validate_components(self):

        if not self.installed_components:
            return

        stock_entry = frappe.get_doc(
            "Stock Entry",
            self.manufacturing_stock_entry
            )

        serials = []
        for comp in self.installed_components:
            serial = comp.component_serial_no

            if comp.qty <= 0:
                frappe.throw("Invalid Quantity1")

            if serial:
                if serial in serials:
                    frappe.throw("Duplicate Componets found!")
                if frappe.db.exists("Device Components Mapping",{
                        "component_serial_no": serial,
                        "parent": ["!=", self.name],
                        "docstatus": ["!=", 2]
                    }) :
                    frappe.throw(f"Component {serial} already used!")
                serials.append(serial)


    @frappe.whitelist()
    def process_qr(self,qr_data):
        try:
            data = frappe.parse_json(qr_data)
        except ValueError:
            frappe.throw("Invalid Qr!")

        if not isinstance(data,dict):
            frappe.throw("Invalid Qr Data!")

        if data.get("serial_no"):
            if data.get("serial_no") != self.device_serial_no:
                frappe.throw("Qr belongs to different Phone")

        if data.get("imei_1"):
            self.imei_1 = data.get("imei_1")
        if data.get("imei_2"):
            self.imei_2 = data.get("imei_2")

        existing_serials = []
        for row in self.installed_components:
            if row.component_serial_no:
                existing_serials.append(row.component_serial_no)

        for comp in data.get("components",[]):

            serial_no = comp.get("serial")

            if serial_no in existing_serials:
                continue

            item = frappe.get_doc("Item", comp.get("item"))
                
            self.append("installed_components", {
                "component_item": item.name,
                "component_serial_no": serial_no,
                "component_batch_no": comp.get("batch"),
                "qty": comp.get("qty", 1),
                "uom": item.stock_uom
                })
            if serial_no:
                existing_serials.append(serial_no)

        self.qr_scanned = 1
        self.scanned_by = frappe.session.user
        self.scanned_on = now_datetime()

        self.save()
        return "Device Population Successfull!!!"