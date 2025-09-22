// Copyright (c) 2025, TEAMPRO and contributors
// For license information, please see license.txt

frappe.ui.form.on('Common Letter Format', {
	onload: function(frm) {
		if(!frm.doc.__islocal){
			frm.add_custom_button(__("Print"), function () {
				var f_name = frm.doc.name
				var  print_format ='Common Letter Format'
				window.open(frappe.urllib.get_full_url("/api/method/frappe.utils.print_format.download_pdf?"
					+ "doctype=" + encodeURIComponent("Common Letter Format")
					+ "&name=" + encodeURIComponent(f_name)
					+ "&trigger_print=1"
					+ "&format=" + print_format
					+ "&no_letterhead=0"
				));
			})
		}
	},
	refresh: function(frm) {
		if(!frm.doc.__islocal){
			frm.add_custom_button(__("Print"), function () {
				var f_name = frm.doc.name
				var  print_format ='Common Letter Format'
				window.open(frappe.urllib.get_full_url("/api/method/frappe.utils.print_format.download_pdf?"
					+ "doctype=" + encodeURIComponent("Common Letter Format")
					+ "&name=" + encodeURIComponent(f_name)
					+ "&trigger_print=1"
					+ "&format=" + print_format
					+ "&no_letterhead=0"
				));
			})
		}
	},

	// provision: function(frm) {
    //     if (frm.doc.provision === "Transfer Letter") {
    //         frm.set_intro("📌 Note: The Salary Annexure will appear in the print only if the content includes <b>'Detailed salary annexure is mentioned below:'</b>.");
    //     } else {
    //         frm.set_intro("");
    //     }
    // }

	provision: function(frm) {
        if (frm.doc.provision === "Transfer Letter") {
            frm.set_df_property(
                "content",
                "description",
                "📌 Note: The Salary Annexure will appear in the print only if the content includes <b>' Detailed salary annexure is mentioned below: '</b>"
            );
        } else {
            frm.set_df_property("content", "description", ""); 
        }
    }
});
