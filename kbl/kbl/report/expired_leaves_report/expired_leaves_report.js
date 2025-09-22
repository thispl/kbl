// Copyright (c) 2016, TEAMPRO and contributors
// For license information, please see license.txt
/* eslint-disable */

frappe.query_reports["Expired Leaves Report"] = {
	"filters": [
    {
        "fieldname": "from_date",
        "label": __("From Date"),
        "fieldtype": "Date",
		"default":frappe.datetime.get_today() 

    },
    {
        "fieldname": "employee",
        "label": __("Employee"),
        "fieldtype": "Link",
        "options": "Employee"
    }
]

};
