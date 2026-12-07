from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_mean_7x7",
        size=7,
        method="average",
    )
    tools.r_mapcalc(
        expression="distill_tpi_scaled_float = (elevation - distill_elev_mean_7x7) / 10.0"
    )
