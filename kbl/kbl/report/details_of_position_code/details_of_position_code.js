// Copyright (c) 2016, TEAMPRO and contributors
// For license information, please see license.txt
/* eslint-disable */

frappe.query_reports["Details of Position Code"] = {
	"filters": [
		{
			"fieldname": "position_code",
			"label": __("Position Code"),
			"fieldtype": "Link",
			"options": "Position Code"
		},
		{
			"fieldname": "sub_code",
			"label": __("Sub Code"),
			"fieldtype": "Link",
			"options": "Sub Code"
		}
	]
};