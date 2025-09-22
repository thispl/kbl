# Copyright (c) 2013, TEAMPRO and contributors
# For license information, please see license.txt
import frappe 
from frappe.utils import getdate, today

def execute(filters=None):
    columns = get_columns()
    data = get_data(filters)
    return columns, data


def get_columns():
    return [
        # {"label": "Sl.No", "fieldname": "sl_no", "fieldtype": "Int", "width": 60},
        {"label": "Position Code", "fieldname": "position_code", "fieldtype": "Link", "options": "Position Code", "width": 120},
        {"label": "Temp Position Code", "fieldname": "temp_position_code", "fieldtype": "Data", "width": 140},
        {"label": "Sub Code", "fieldname": "sub_code", "fieldtype": "Link", "options": "Sub Code", "width": 160},
        {"label": "Emp ID", "fieldname": "employee", "fieldtype": "Data", "width": 120},
        {"label": "Emp Name", "fieldname": "employee_name", "fieldtype": "Data", "width": 160},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 100},
        {"label": "Date of Joining", "fieldname": "date_of_joining", "fieldtype": "Date", "width": 120},
        {"label": "Designation", "fieldname": "designation", "fieldtype": "Link", "options": "Designation", "width": 140},
        {"label": "Resignation Date", "fieldname": "resignation_letter_date", "fieldtype": "Date", "width": 120},
        {"label": "Relieving Date", "fieldname": "relieving_date", "fieldtype": "Date", "width": 120},
    ]


# def get_data(filters):
#     position_code = filters.get("position_code")
#     sub_code =filters.get("sub_code")
#     data = []

#     employees = frappe.db.sql("""
#         SELECT
#             e.employee_number as employee,
#             e.employee_name,
#             e.position_code,
#             e.temp_code,
#             e.sub_code,
#             e.designation,
#             e.date_of_joining,
#             e.status,
#             r.resignation_letter_date,
#             e.relieving_date
#         FROM `tabEmployee` e
#         LEFT JOIN `tabResignation Form` r
#             ON r.employee = e.name
#         WHERE (e.position_code = %(pos)s OR e.temp_code = %(temp)s)
#         ORDER BY e.date_of_joining
#     """, {"pos": position_code, "temp": f"Temp-{position_code}"}, as_dict=1)

#     sl = 1
#     for emp in employees:
#         status =emp.status
#         # if emp.relieving_date and getdate(emp.relieving_date) <= getdate(today()):
#         #     status = "Left"
#         # elif emp.resignation_letter_date and not emp.relieving_date:
#         #     status = "Active"

#         relieving_date = emp.relieving_date if status == "Left" else None

#         row = {
#             # "sl_no": sl,
#             "position_code": emp.position_code,
#             "temp_position_code": emp.temp_code,
#             "sub_code": emp.sub_code,
#             "employee": emp.employee,
#             "employee_name": emp.employee_name,
#             "status": status,
#             "date_of_joining": emp.date_of_joining,
#             "designation": emp.designation,
#             "resignation_letter_date": emp.resignation_letter_date,
#             "relieving_date": relieving_date,
#         }
#         data.append(row)
#         # sl += 1

#     return data


def get_data(filters):
    position_code = filters.get("position_code")
    sub_code = filters.get("sub_code")
    data = []

    conditions = []
    values = {}
    
    if position_code:
        conditions.append("(e.position_code = %(pos)s OR e.temp_code = %(temp)s)")
        values["pos"] = position_code
        values["temp"] = f"Temp-{position_code}"

    if sub_code:
        conditions.append("e.sub_code = %(sub)s")
        values["sub"] = sub_code

    where_clause = " AND ".join(conditions) if conditions else "1=1"

    employees = frappe.db.sql(f"""
        SELECT
            e.employee as employee,
            e.employee_name,
            e.position_code,
            e.temp_code,
            e.sub_code,
            e.designation,
            e.date_of_joining,
            e.status,
            r.resignation_letter_date,
            e.relieving_date
        FROM `tabEmployee` e
        LEFT JOIN `tabResignation Form` r
            ON r.employee = e.name
        WHERE {where_clause}
        ORDER BY e.date_of_joining
    """, values, as_dict=1)

    for emp in employees:
        status = emp.status
        relieving_date = emp.relieving_date if status == "Left" else None

        row = {
            "position_code": emp.position_code,
            "temp_position_code": emp.temp_code,
            "sub_code": emp.sub_code,
            "employee": emp.employee,
            "employee_name": emp.employee_name,
            "status": status,
            "date_of_joining": emp.date_of_joining,
            "designation": emp.designation,
            "resignation_letter_date": emp.resignation_letter_date,
            "relieving_date": relieving_date,
        }
        data.append(row)

    return data
