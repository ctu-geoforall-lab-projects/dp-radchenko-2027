from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.r_n_neighbor_smooth(raster="elevation", window=5, output="bench_elevation_smoothed")
