from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="boundary_state", res=500)
    tools.v_to_rast(
        input="boundary_state",
        type="area",
        use="cat",
        output="distill_state_grid_500m",
    )
    tools.r_resamp_stats(
        input="elevation",
        output="distill_state_elev_median_500m",
        method="median",
    )
