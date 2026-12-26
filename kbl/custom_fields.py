import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields
from frappe.custom.doctype.property_setter.property_setter import make_property_setter


JOB_OFFER_VARIABLE_PAY_CLIENT_SCRIPT = """frappe.ui.form.on("Job Offer", {
	refresh(frm) {
		kbl_toggle_variable_pay(frm);
	},

	add_point(frm) {
		kbl_show_variable_pay_input(frm);
		frm.set_df_property("add_point", "hidden", 1);
		frm.refresh_field("add_point");
	},
});

function kbl_toggle_variable_pay(frm) {
	const has_variable_pay = Boolean(frm.doc.variable_pay);
	frm.set_df_property("variable_pay", "hidden", 0);
	if (has_variable_pay) {
		kbl_show_variable_pay_input(frm);
	} else {
		kbl_hide_variable_pay_input(frm);
	}
	frm.set_df_property("add_point", "hidden", has_variable_pay);
}

function kbl_show_variable_pay_input(frm) {
	const field = frm.fields_dict.variable_pay;
	if (field && field.$wrapper) {
		field.$wrapper.find(".control-input").show();
	}
}

function kbl_hide_variable_pay_input(frm) {
	const field = frm.fields_dict.variable_pay;
	if (field && field.$wrapper) {
		field.$wrapper.find(".control-input").hide();
	}
}
"""


def sync_job_offer_compensation_customizations():
	create_custom_fields(
		{
			"Job Offer": [
				{
					"fieldname": "variable_pay",
					"label": "Additional Terms and Conditions",
					"fieldtype": "Small Text",
					"insert_after": "fixed_remuneration_1",
					"hidden": 0,
				},
				{
					"fieldname": "add_point",
					"label": "Add Point",
					"fieldtype": "Button",
					"insert_after": "variable_pay",
				},
				{
					"fieldname": "add_incentives_list",
					"label": "Add Incentives List",
					"fieldtype": "Table",
					"options": "Job Offer Incentive",
					"insert_after": "add_point",
				},
			]
		},
		update=True,
	)
	sync_job_offer_variable_pay_client_script()
	sync_job_offer_is_ctc_label()


def sync_job_offer_is_ctc_label():
	name = frappe.db.exists(
		"Property Setter",
		{"doc_type": "Job Offer", "field_name": "is_ctc", "property": "label"},
	)
	if name:
		property_setter = frappe.get_doc("Property Setter", name)
		if property_setter.value != "CTC P.A":
			property_setter.value = "CTC P.A"
			property_setter.save(ignore_permissions=True)
	else:
		make_property_setter("Job Offer", "is_ctc", "label", "CTC P.A", "Data")


def sync_job_offer_variable_pay_client_script():
	name = "Job Offer Variable Pay-Form"
	exists = frappe.db.exists("Client Script", name)
	if exists:
		script = frappe.get_doc("Client Script", name)
	else:
		script = frappe.new_doc("Client Script")
		script.name = name

	script.update(
		{
			"dt": "Job Offer",
			"view": "Form",
			"enabled": 1,
			"script": JOB_OFFER_VARIABLE_PAY_CLIENT_SCRIPT,
		}
	)
	if exists:
		script.save(ignore_permissions=True)
	else:
		script.insert(ignore_permissions=True)


def sync_job_offer_incentives_custom_field():
	sync_job_offer_compensation_customizations()
