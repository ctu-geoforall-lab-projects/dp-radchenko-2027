from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=30)
    tools.v_surf_rst(
        input="elev_points",
        zcolumn="value",
        elevation="distill_elev_rst_30m",
        overwrite=True,
    )
    tools.r_slope_aspect(
        elevation="distill_elev_rst_30m",
        slope="distill_elev_rst_slope_30m",
        format="degrees",
        overwrite=True,
    )
