from grass.tools import Tools
import grass.script

tools = Tools()

tools.v_patch(input=["hospitals", "firestations"], output="distill_emergency_pts")

with grass.script.RegionManager():
    tools.g_region(raster="soils", res="30")
    tools.v_kernel(
        input="distill_emergency_pts",
        output="distill_emergency_kde_30m",
        radius=1000,
        kernel="gaussian",
    )
