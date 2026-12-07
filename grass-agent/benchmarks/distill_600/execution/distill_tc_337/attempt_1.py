from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="landuse", res=50)
    tools.v_kernel(
        input="geonames",
        output="distill_geonames_kde_1500m",
        radius=1500,
        kernel="gaussian",
    )
