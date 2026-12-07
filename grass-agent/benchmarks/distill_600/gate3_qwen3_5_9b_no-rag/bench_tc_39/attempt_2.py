from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes", force=True)

try:
    bench_lakes_poly = tools.r_to_vect(input="lakes", output="bench_lakes_polygons", type="polygons")
except AttributeError:
    bench_lakes_poly = "bench_lakes_polygons"

bench_lake_buffer_poly = tools.v_buffer(input=bench_lakes_poly, output="bench_lake_buffer", distance=100)

bench_lake_buffer_raster = tools.v_to_rast(input=bench_lake_buffer_poly, use="categorized", output="bench_lake_buffer_raster")

print("Processing complete.")
