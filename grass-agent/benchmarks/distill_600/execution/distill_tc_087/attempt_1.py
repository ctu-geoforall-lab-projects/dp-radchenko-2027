from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="boundary_region,distill_region_perim_stats")

tools.v_db_addtable(map="distill_region_perim_stats")

tools.v_db_addcolumn(
    map="distill_region_perim_stats",
    columns="perim_km double precision,area_sqkm double precision",
)

tools.v_to_db(
    map="distill_region_perim_stats",
    type="boundary",
    option="perimeter",
    columns="perim_km",
    units="kilometers",
)

tools.v_to_db(
    map="distill_region_perim_stats",
    type="boundary",
    option="area",
    columns="area_sqkm",
    units="kilometers",
)
