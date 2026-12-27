import frappe

from helpdesk.www.helpdesk.index import get_brand


@frappe.whitelist(allow_guest=True)  # nosemgrep
def get_config():
    fields = [
        "brand_name",
        "brand_logo",
        "favicon",
        "prefer_knowledge_base",
        "setup_complete",
        "skip_email_workflow",
        "is_feedback_mandatory",
        "restrict_tickets_by_agent_group",
        "assign_within_team",
        "disable_saved_replies_global_scope",
        "enable_comment_reactions",
    ]
    res = frappe.get_value(doctype="HD Settings", fieldname=fields, as_dict=True)

    brand = get_brand()
    res.brand_name = res.brand_name or brand.get("title")
    res.brand_logo = res.brand_logo or brand.get("logo")
    res.favicon = (
        res.favicon
        or brand.get("favicon")
        or frappe.db.get_single_value("Website Settings", "favicon")
        or "/assets/helpdesk/desk/favicon.svg"
    )
    return res
