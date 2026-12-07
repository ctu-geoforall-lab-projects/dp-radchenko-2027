from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.r_null(map="elevation", setnull="200-10000")  # Assuming elevation values greater than 200 should be set to null
    tools.g_rename(raster="elevation,elevation_renamed")
    tools.g_rename(raster="elevation_renamed,bench_elevation_below_200")
