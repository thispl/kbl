// Copyright (c) 2024, TEAMPRO and contributors
// For license information, please see license.txt

frappe.ui.form.on('Resignation Form', {
    refresh(frm) {
        frappe.call({
            method: "kbl.custom.get_user_roles",
            args: {
                user: frappe.session.user
            },
            callback: function(response) {
                let roles = response.message || [];
                if (!roles.includes("HR Manager")) {
                    if (frm.doc.workflow_state !== 'Approved') {
                        $("button[data-original-title='Print']").hide();
                               
                    }
                } 
            }
        });

        // if(!frm.doc.__islocal){
		// 	if (frm.doc.docstatus ==1 && frm.doc.user_id){
		// 		if (!frm.doc.trigger_box && (frappe.user.has_role(['CEO']) || frappe.user.has_role(['HR User']))){
		// 			frm.add_custom_button(__("Trigger Mail"), function () {
		// 				frappe.call({
		// 					method: 'kbl.kbl.doctype.resignation_form.resignation_form.relieving_form_approval',
		// 					args: {
		// 						name: frm.doc.name,
        //                         employee_name: frm.doc.employee_name,
        //                         user_id: frm.doc.user_id,
        //                         branch_mail: frm.doc.branch_mail   
		// 					},
		// 					freeze: true,  
		// 					freeze_message: __("<strong style='color: white;font-size:26px;'><b>Email Triggering....</b></strong>"),
		// 					callback: function() {
		// 						frm.set_value('trigger_box', 1);
		// 						frappe.msgprint("Email triggered successfully.");
		// 						frm.save('Update').then(() => {
		// 							frm.reload_doc();
		// 						});
		// 					}
        //                     // after_save: function(frm) {
		// 					// 	if (frm.doc.docstatus === 1 && !frm.doc.trigger_box && frappe.user.has_role('CEO')) {
		// 					// 		frm.reload_doc();
		// 					// 	}
		// 					// }
		// 				});
		// 			});
		// 		}
		// 	}
		// }
		// if (frm.doc.docstatus == 1) {
        //     if (frm.doc.eligible_for_relieving_support) {
        //         frappe.call({
        //             method: 'kbl.kbl.doctype.resignation_form.resignation_form.relieving_letter_mail',
        //             args: {
        //                 name: frm.doc.name,
        //                 user_id: frm.doc.user_id,
        //                 branch_mail: frm.doc.branch_mail,
        //                 employee_name: frm.doc.employee_name
        //             },
        //             freeze: true,
        //             freeze_message: __("<strong style='color: white;font-size:26px;'><b>Email Triggering....</b></strong>"),
        //             callback: function() {
        //                 frappe.msgprint("Relieving letter email sent successfully.");
        //             }
        //         });
        //     } else {
        //         frappe.msgprint("Email not triggered — 'Eligible for Relieving Support' is not selected.");
        //     }
        // }
    }
});


