from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="census,distill_census_area_hectares", overwrite=True)

tools.v_db_addcolumn(
    map="distill_census_area_hectares",
    columns="area_ha double precision",
)

tools.v_to_db(
    map="distill_census_area_hectares",
    option="area",
    columns="area_ha",
    units="hectares",
    overwrite=True,
)
