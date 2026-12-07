from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="boundary_region,distill_region_perim_stats", overwrite=True)

tools.v_db_addtable(
    map="distill_region_perim_stats",
    columns="perim_km double precision,area_sqkm double precision",
)

tools.v_to_db(
    map="distill_region_perim_stats",
    type="centroid",
    option="perimeter",
    columns="perim_km",
    units="kilometers",
    overwrite=True,
)

tools.v_to_db(
    map="distill_region_perim_stats",
    type="centroid",
    option="area",
    columns="area_sqkm",
    units="kilometers",
    overwrite=True,
)
