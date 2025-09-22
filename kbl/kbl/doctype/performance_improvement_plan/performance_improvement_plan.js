// Copyright (c) 2024, TEAMPRO and contributors
// For license information, please see license.txt

frappe.ui.form.on('Performance Improvement Plan', {
	relieving_from_the_services_of_the_company(frm){
		if(frm.doc.relieving_from_the_services_of_the_company==1)
			frm.set_value('target_based',0)
	},
	target_based(frm){
		if(frm.doc.target_based==1)
			frm.set_value('relieving_from_the_services_of_the_company',0)
	},
	refresh: function(frm) {
		if(!frm.doc.__islocal){
			frm.add_custom_button(__("Print"), function () {
				var f_name = frm.doc.name
				let print_format;
				if (frm.doc.target_based){
					print_format = "PIP Target";
				}
				else if (frm.doc.relieving_from_the_services_of_the_company) {
					print_format = "Performance Improvement Plan";
				} 
				else {
					print_format = "PIP Letter";
				}
				window.open(frappe.urllib.get_full_url("/api/method/frappe.utils.print_format.download_pdf?"
					+ "doctype=" + encodeURIComponent("Performance Improvement Plan")
					+ "&name=" + encodeURIComponent(f_name)
					+ "&trigger_print=1"
					+ "&format=" + print_format
					+ "&no_letterhead=0"
				));
			})
			if (frm.doc.docstatus ==1){
				if (!frm.doc.email_send){
					frm.add_custom_button(__("Trigger Mail"), function () {
						frappe.call({
							method: 'kbl.kbl.doctype.performance_improvement_plan.performance_improvement_plan.trigger_mail',
							args: {
								name: frm.doc.name
							},
							freeze: true,  
							freeze_message: __("<strong style='color: white;font-size:26px;'><b>Email Triggering....</b></strong>"),
							callback: function() {
								frm.set_value('email_send', 1);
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
		
	},
	last_date_to_achieve_target(frm){
		frm.set_value("month",frm.doc.last_date_to_achieve_target)
	},
	// relieving_from_the_services_of_the_company(frm){
	// 	if(frm.doc.employee){
	// 		frappe.call({
	// 			method:"kbl.kbl.doctype.performance_improvement_plan.performance_improvement_plan.get_application_date",
	// 			args:{
	// 				employee:frm.doc.employee
	// 			},
	// 			callback(r){
	// 				if (r.message) {
	// 					console.log(r.message)
	// 					frm.set_value('application_date', r.message);
	// 				}
	// 			}
	// 		});
	// 	}
	// }
});
