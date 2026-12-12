class PhoenixQualityInspection:

    def set_child_row_reference(self):
        if not self.custom_smart_phone_mapping:
            super().set_child_row_reference()

    def update_qc_reference(self, remove_reference=False):
        if not self.custom_smart_phone_mapping:
            super().update_qc_reference(remove_reference)