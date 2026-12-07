from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.v_mkgrid(
        map="distill_soils_grid_6x6",
        grid="6,6",
        position="region",
        overwrite=True,
    )

tools.v_db_addcolumn(
    map="distill_soils_grid_6x6",
    columns="area_ha double precision",
)
tools.v_to_db(
    map="distill_soils_grid_6x6",
    option="area",
    columns="area_ha",
    units="hectares",
    overwrite=True,
)
