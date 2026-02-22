import logging

_logger = logging.getLogger(__name__)


def post_init_hook(env):
    company_obj = env["res.company"]
    location_obj = env["stock.location"]
    ir_model_data = env["ir.model.data"]

    for company in company_obj.search([]):
        # Check if FLT already exists for this company
        if not location_obj.search(
            [("name", "=", "FLT"), ("company_id", "=", company.id)]
        ):
            new_location = location_obj.create(
                {
                    "name": "FLT",
                    "location_id": env.ref("stock.stock_location_locations").id,
                    "usage": "view",
                    "company_id": company.id,
                }
            )

            # Create an XML ID for it
            xml_id = f"stock_location_flt_{company.id}"
            ir_model_data.create(
                {
                    "name": xml_id,
                    "module": "hr_fleet_stock_wvt",
                    "model": "stock.location",
                    "res_id": new_location.id,
                    "noupdate": True,
                }
            )
