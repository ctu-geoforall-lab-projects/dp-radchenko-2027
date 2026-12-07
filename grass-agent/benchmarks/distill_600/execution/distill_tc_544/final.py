from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_clump(input="landuse", output="distill_landuse_clumps_8n", flags="d")
