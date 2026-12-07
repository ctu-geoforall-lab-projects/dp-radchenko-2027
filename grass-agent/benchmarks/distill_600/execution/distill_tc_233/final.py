from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.g_copy(vector="zipcodes,distill_zipcodes_elev_zonal_table", overwrite=True)
    tools.v_rast_stats(
        map="distill_zipcodes_elev_zonal_table",
        raster="elevation",
        column_prefix="elv",
        type="area",
        method=[
            "number",
            "minimum",
            "maximum",
            "range",
            "average",
            "stddev",
            "variance",
            "coeff_var",
            "sum",
        ],
    )
