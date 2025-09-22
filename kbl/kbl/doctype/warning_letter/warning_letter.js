// Copyright (c) 2024, TEAMPRO and contributors
// For license information, please see license.txt

frappe.ui.form.on('Warning Letter', {
	refresh: function(frm) {
		if(!frm.doc.__islocal){
			if (frm.doc.docstatus ==1){
				if (!frm.doc.email_sent){
					frm.add_custom_button(__("Trigger Mail"), function () {
						frappe.call({
							method: 'kbl.kbl.doctype.warning_letter.warning_letter.warning_letter_mail',
							args: {
								name: frm.doc.name,
								user_id: frm.doc.user_id,
                                branch_mail_id: frm.doc.branch_mail_id,
								issue_type: frm.doc.issue_type
							},
							freeze: true,  
							freeze_message: __("<strong style='color: white;font-size:26px;'><b>Email Triggering....</b></strong>"),
							callback: function() {
								frm.set_value('email_sent', 1);
								frm.remove_custom_button("Trigger Mail");
								frappe.msgprint("Email triggered successfully.");
								frm.save('Update');
								
									// frm.reload_doc();
								
							}
							
						});
					});
				}
			}
		}

	}
});
