from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 meters
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100, column="buff_dist")

# Rasterize the buffered areas
with grass.script.RegionManager():
    tools.g_region(easting=635000, northing=216500, nsres=10, ewres=10)
    tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="cat", type="area")
