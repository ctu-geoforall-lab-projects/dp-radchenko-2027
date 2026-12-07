from grass.tools import Tools
import grass.script

tools = Tools()

# Buffer the stream network by 100 meters
tools.v_buffer(
    input="streams",
    type="line",
    output="bench_streams_buffer_100m",
    distance=100,
)

# Rasterize the buffered areas, matching the elevation raster region/resolution
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="bench_streams_buffer_100m",
        type="area",
        output="bench_streams_buffer_raster",
        use="value",
        value=1,
    )
