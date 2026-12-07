from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res="10")
    tools.r_slope_aspect(elevation="elevation", slope="slope", aspect="aspect")
    tools.r_shade(map="elevation", shade="aspect", brighten=55, azimuth=315, altitude=45, output="bench_relief")
