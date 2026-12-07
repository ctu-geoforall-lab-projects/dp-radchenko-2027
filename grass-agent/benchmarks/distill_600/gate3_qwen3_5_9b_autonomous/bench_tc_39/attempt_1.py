from grass.tools import Tools
import grass.script as gs
tools = Tools()

tools.v_to_rast(input="lakes", output="bench_lake_polygons", type="area")
tools.v_buffer(input="bench_lake_polygons", distance=100, overwrite=True, output="bench_lake_buffer")
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", type="area", flags={"-a": True}, overwrite=True)
