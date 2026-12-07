from grass.tools import Tools

tools = Tools()

tools.g_copy(vector="census,distill_census_area_perim", overwrite=True)
tools.v_db_addcolumn(
    map="distill_census_area_perim",
    columns="area_hectares double precision,perim_m double precision"
)
tools.v_to_db(
    map="distill_census_area_perim",
    type="centroid",
    option="area",
    columns="area_hectares",
    units="hectares",
    overwrite=True
)
tools.v_to_db(
    map="distill_census_area_perim",
    type="centroid",
    option="perimeter",
    columns="perim_m",
    units="meters",
    overwrite=True
)
