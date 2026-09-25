# Copyright (c) 2013, TEAMPRO and contributors
# For license information, please see license.txt

import frappe
from hrms.hr.doctype.leave_application.leave_application import get_leave_details

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    return columns, data

def get_columns():
    return [
        {"label": "Employee", "fieldname": "employee", "fieldtype": "Link", "options": "Employee", "width": 180},
        {"label": "Leave Type", "fieldname": "leave_type", "fieldtype": "Data", "width": 160},
        {"label": "Total Allocated Leave", "fieldname": "total_leaves", "fieldtype": "Float", "width": 160},
        {"label": "Expired Leave", "fieldname": "expired_leaves", "fieldtype": "Float", "width": 160},
        {"label": "Used Leave", "fieldname": "leaves_taken", "fieldtype": "Float", "width": 160},
        {"label": "Pending Leave", "fieldname": "pending_leaves", "fieldtype": "Float", "width": 160},
        {"label": "Available Leave", "fieldname": "remaining_leaves", "fieldtype": "Float", "width": 160},
    ]

def get_data(filters):
    date = filters.get("from_date") or frappe.utils.today()
    employee = filters.get("employee")

    employees = []
    if employee:
        employees = [employee]
    else:
        employees = frappe.get_all(
            "Employee",
            filters={"status": "Active"},
            pluck="name"
        )

    rows = []
    for emp in employees:
        leave_data = get_leave_details(emp, date)

        for leave_type, values in leave_data["leave_allocation"].items():
            rows.append({
                "employee": emp,
                "leave_type": leave_type,
                "total_leaves": values["total_leaves"],
                "expired_leaves": values["expired_leaves"],
                "leaves_taken": values["leaves_taken"],
                "pending_leaves": values["leaves_pending_approval"],
                "remaining_leaves": values["remaining_leaves"],
            })

    return rows
