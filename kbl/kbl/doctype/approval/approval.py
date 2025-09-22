# Copyright (c) 2024, TEAMPRO and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class Approval(Document):
    @frappe.whitelist()
    def submit_leave_doc(self, doctype, name, workflow_state):
        doc = frappe.get_doc(doctype, name)

        if workflow_state == "Approved":
            doc.status = "Approved"
            doc.workflow_state = workflow_state
            doc.save(ignore_permissions=True)
            doc.submit()

        elif workflow_state == "Rejected" and doctype == "Leave Application":
            doc.status = "Rejected"
            doc.workflow_state = workflow_state
            doc.save(ignore_permissions=True) 

        return {
            "status": doc.status,
            "workflow_state": doc.workflow_state,
            "name": doc.name
        }
    
    # @frappe.whitelist(allow_guest=True)
    # def submit_att_doc(self, doctype, name, workflow_state):
    #     doc = frappe.get_doc(doctype, name)
    #     if workflow_state == 'Rejected':
    #         doc.workflow_state = 'Rejected'
    #         doc.save(ignore_permissions=True)
    #         doc.submit()
    #     if workflow_state == 'Pending for Sales Manager':
    #         doc.workflow_state = 'Approved'
    #         doc.save(ignore_permissions=True)
    #         doc.submit()
    #     if workflow_state == 'Pending for Reporting Manager':
    #         doc.workflow_state = 'Pending for HR'
    #         doc.save(ignore_permissions=True)
    #     if workflow_state == 'Pending for HR':
    #         doc.workflow_state = 'Approved by HR'
    #         doc.save(ignore_permissions=True)
    #         doc.submit()
    #     return "ok"

    @frappe.whitelist()
    def submit_att_doc(self, doctype=None, name=None, workflow_state=None):
        doc = frappe.get_doc(doctype, name)

        if workflow_state == 'Pending for Sales Manager':
            doc.workflow_state = 'Approved'
            doc.save(ignore_permissions=True)
            doc.submit()

        elif workflow_state == 'Pending for Reporting Manager':
            doc.workflow_state = 'Pending for HR'
            doc.save(ignore_permissions=True)

        elif workflow_state == 'Pending for HR':
            doc.workflow_state = 'Approved by HR'
            doc.save(ignore_permissions=True)
            doc.submit()

        elif workflow_state == 'Rejected':
            doc.workflow_state = 'Rejected'
            doc.save(ignore_permissions=True)
            doc.cancel()

        return {"workflow_state": doc.workflow_state, "name": doc.name}
