from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="lakes")

lakes_poly = "lake_poly"
tools.r_to_vect(input="lakes", output=lakes_poly, type="area", flags="-s-c-t")

bench_lake_buffer = "bench_lake_buffer"
tools.v_buffer(input=lakes_poly, output=bench_lake_buffer, distances=100, units="meters")

bench_lake_buffer_raster = "bench_lake_buffer_raster"
tools.v_to_rast(input=bench_lake_buffer, output=bench_lake_buffer_raster, type="area", use="cat", overwrite=True)
