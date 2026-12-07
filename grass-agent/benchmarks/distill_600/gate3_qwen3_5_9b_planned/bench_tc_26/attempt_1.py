from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.r_watershed(elevation="elevation", flowaccumulation="bench_accumulation", stream="bench_streams", threshold=20)
    tools.v_extract(input="bench_streams", cats=None, type="cell", output="bench_streams_raster")
