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
        {"label": "Emp ID", "fieldname": "employee", "fieldtype": "Link","options": "Employee", "width": 120},
        {"label": "Emp Name", "fieldname": "employee_name", "fieldtype": "Data", "width": 160},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 100},
        {"label": "Date of Joining", "fieldname": "date_of_joining", "fieldtype": "Date", "width": 120},
        {"label": "Designation", "fieldname": "designation", "fieldtype": "Link", "options": "Designation", "width": 140},
        {"label": "Resignation Date", "fieldname": "resignation_letter_date", "fieldtype": "Date", "width": 120},
        {"label": "Relieving Date", "fieldname": "relieving_date", "fieldtype": "Date", "width": 120},
    ]





# def get_data(filters):
#     position_code = filters.get("position_code")
#     sub_code = filters.get("sub_code")
#     data = []

#     conditions = []
#     values = {}
    
#     if position_code:
#         conditions.append("(e.position_code = %(pos)s OR e.temp_code = %(temp)s)")
#         values["pos"] = position_code
#         values["temp"] = f"Temp-{position_code}"

#     if sub_code:
#         conditions.append("e.sub_code = %(sub)s")
#         values["sub"] = sub_code

#     where_clause = " AND ".join(conditions) if conditions else "1=1"

#     employees = frappe.db.sql(f"""
#         SELECT
#             e.employee as employee,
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
#         WHERE {where_clause}
#         ORDER BY e.date_of_joining
#     """, values, as_dict=1)

#     for emp in employees:
#         status = emp.status
#         relieving_date = emp.relieving_date if status == "Left" else None

#         row = {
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
        ORDER BY
            CASE 
                WHEN e.status = 'Active' THEN 1
                WHEN e.status = 'Inactive' THEN 2
                WHEN e.status = 'Suspended' THEN 3
                WHEN e.status = 'Left' THEN 4
                ELSE 5
            END,
            CASE 
                WHEN e.position_code IS NULL OR e.position_code = '' THEN 999999
                ELSE CAST(e.position_code AS UNSIGNED)
            END
    """, values, as_dict=1)

    for emp in employees:
        relieving_date = emp.relieving_date if emp.status == "Left" else None

        row = {
            "position_code": emp.position_code,
            "temp_position_code": emp.temp_code,
            "sub_code": emp.sub_code,
            "employee": emp.employee,
            "employee_name": emp.employee_name,
            "status": emp.status,
            "date_of_joining": emp.date_of_joining,
            "designation": emp.designation,
            "resignation_letter_date": emp.resignation_letter_date,
            "relieving_date": relieving_date,
        }
        data.append(row)

    return data
