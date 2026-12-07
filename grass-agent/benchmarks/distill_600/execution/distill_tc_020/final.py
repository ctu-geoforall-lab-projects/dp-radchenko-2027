from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="zipcodes,distill_zipcodes_metrics", overwrite=True)

for column_definition in ("area_ha double precision", "perim_km double precision"):
    try:
        tools.v_db_addcolumn(map="distill_zipcodes_metrics", columns=column_definition)
    except Exception:
        pass

tools.v_to_db(
    map="distill_zipcodes_metrics",
    type="centroid",
    option="area",
    columns="area_ha",
    units="hectares",
    overwrite=True,
)

tools.v_to_db(
    map="distill_zipcodes_metrics",
    type="centroid",
    option="perimeter",
    columns="perim_km",
    units="kilometers",
    overwrite=True,
)
