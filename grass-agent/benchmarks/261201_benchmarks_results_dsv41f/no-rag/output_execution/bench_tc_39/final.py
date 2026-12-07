from grass.tools import Tools
tools = Tools()

tools.r_to_vect(input="lakes", output="lakes_poly", type="area")
tools.v_buffer(input="lakes_poly", output="bench_lake_buffer", distance=100)
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", use="value", value=1)
