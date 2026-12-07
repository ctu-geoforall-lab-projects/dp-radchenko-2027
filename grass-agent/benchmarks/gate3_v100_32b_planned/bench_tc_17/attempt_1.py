from grass.tools import Tools
tools = Tools()

import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", res="5", flags="a")

tools.r_resamp_rst(input="elevation", ew_res=5, ns_res=5, elevation="bench_elevation_smoothed")
