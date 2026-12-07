from grass.tools import Tools
tools = Tools()
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100, overwrite=True)
with tools.import_grass_script():
    with tools.grass_script_RegionManager():
        tools.g_region(raster="elevation")
        tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="cat", type="area", overwrite=True)
