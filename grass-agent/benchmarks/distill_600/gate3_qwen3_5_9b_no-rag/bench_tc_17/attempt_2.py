from grass.tools import Tools
import grass.script
with grass.script.RegionManager():
    tools.r_mapwindow(raster="elevation", window=5, output="bench_elevation_smoothed")
