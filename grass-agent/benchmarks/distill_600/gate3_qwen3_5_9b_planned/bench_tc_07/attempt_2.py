from grass.tools import Tools
import grass.script
tools = Tools()
input_boundary = "boundary.shp"
buffered_output = "bench_boundary_buffer"
elevation_map = "elevation"
with grass.script.RegionManager():
    tools.v_to_rast(input=input_boundary, layer=1, output=buffered_output, type="area", where=None)
    buffered_stats = tools.v_zone(output=buffered_output, raster=elevation_map, column="bench_mean_elev")
    tools.g_export(mapfile=f"{buffered_output}.csv", table=buffered_stats)
