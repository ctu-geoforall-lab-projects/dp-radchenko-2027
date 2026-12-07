from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="elev_points",
        type="point",
        use="attr",
        attribute_column="value",
        output="elev_points_value_tmp",
        overwrite=True,
    )
    tools.r_surf_idw(
        input="elev_points_value_tmp",
        output="distill_elev_idw_from_pts",
        npoints=12,
        overwrite=True,
    )
    tools.g_remove(name="elev_points_value_tmp", type="raster")
