from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="boundary_region,distill_region_area_metrics", overwrite=True)
tools.v_db_addtable(map="distill_region_area_metrics")
tools.v_db_addcolumn(
    map="distill_region_area_metrics",
    columns="area_ha double precision,perim_km double precision",
)
tools.v_to_db(
    map="distill_region_area_metrics",
    type="centroid",
    option="area",
    columns="area_ha",
    units="hectares",
    overwrite=True,
)
tools.v_to_db(
    map="distill_region_area_metrics",
    type="centroid",
    option="perimeter",
    columns="perim_km",
    units="kilometers",
    overwrite=True,
)
