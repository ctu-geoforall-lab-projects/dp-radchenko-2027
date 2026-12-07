from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_slope_for_geol_zonal",
        format="degrees",
        overwrite=True,
    )

tools.g_copy(vector="geology,distill_geology_slope_stats", overwrite=True)

tools.v_rast_stats(
    map="distill_geology_slope_stats",
    type="area",
    raster="distill_slope_for_geol_zonal",
    column_prefix="slp",
    method=[
        "number",
        "null_cells",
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
