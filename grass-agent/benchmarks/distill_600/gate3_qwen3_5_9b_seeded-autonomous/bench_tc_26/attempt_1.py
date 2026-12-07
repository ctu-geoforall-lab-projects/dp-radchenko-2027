from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.r_watershed(elevation="elevation", flowaccumulation="bench_accumulation", stream=None, flags="-a")
    tools.v_extract(input="streams", output="bench_streams_raster", type="point,line,boundary,centroid,area,face", cats="[21,", 10000)")
