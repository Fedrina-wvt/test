import logging

_logger = logging.getLogger(__name__)


def post_init_hook(env):
    company_obj = env["res.company"]
    location_obj = env["stock.location"]
    ir_model_data = env["ir.model.data"]

    for company in company_obj.search([]):

        warehouse = (
            env["stock.warehouse"]
            .sudo()
            .search([("company_id", "=", company.id)], limit=1)
        )
        # Check if FLT already exists for this company
        if not location_obj.search(
            [("name", "=", "Equipments"), ("company_id", "=", company.id)]
        ):
            new_location = location_obj.create(
                {
                    "name": "Equipments",
                    "location_id": warehouse.view_location_id.id,
                    "usage": "internal",
                    "company_id": company.id,
                }
            )

            # Create an XML ID for it
            xml_id = f"stock_location_equipment_{company.id}"
            ir_model_data.create(
                {
                    "name": xml_id,
                    "module": "maintenance_stock_wvt",
                    "model": "stock.location",
                    "res_id": new_location.id,
                    "noupdate": True,
                }
            )
            company.equipment_location_id = new_location.id
