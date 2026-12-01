"""2026-12-01: YouTube is now its own choice in Profile Links. Links saved earlier as
"Other" with the name "YouTube" become platform YouTube, so they show the same way and the
link finder doesn't add the same channel again."""

import frappe


def execute():
	frappe.db.sql(
		"""update `tabBusiness Profile Link`
		set platform = 'YouTube', label = null
		where platform = 'Other' and lower(trim(label)) = 'youtube'"""
	)
