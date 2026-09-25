import frappe
from frappe.model.document import Document
import csv
import os

class UploadTemplate(Document):

    def validate(self):
        if self.attach:
            file_path = frappe.utils.file_manager.get_file_path(self.attach)

            if os.path.exists(file_path):
                updated_count = 0
                with open(file_path, "r", encoding="utf-8-sig") as f:  
                    reader = csv.DictReader(f)
                    for row in reader:
                        employee_id = row.get("Employee")
                        reports_to = row.get("Reports To")


                        if not employee_id:
                            continue

                        if frappe.db.exists("Employee", employee_id):
                            frappe.db.set_value("Employee", employee_id, "reports_to", reports_to)
                            updated_count += 1
                        else:
                            frappe.log_error(f"Employee {employee_id} not found", "Employee CSV Update")

                frappe.db.commit()
                frappe.msgprint(f"{updated_count} Employee records updated successfully!")
