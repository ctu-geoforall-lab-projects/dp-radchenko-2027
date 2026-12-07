from grass.tools import Tools
import grass.script
with grass.script.RegionManager():
    tools.r_focal(raster="elevation", method="mean", size=5, out="bench_elevation_smoothed")
