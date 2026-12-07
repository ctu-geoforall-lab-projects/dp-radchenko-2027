from grass.tools import Tools
tools = Tools()

# Calculate flow accumulation and drainage direction
accumulation_raster = "bench_accumulation"
drainage_raster = "drainage_direction"
tools.r_watershed(elevation="elevation", accumulation=accumulation_raster, drainage=drainage_raster, threshold=20)

# Extract stream cells where accumulation exceeds 20
stream_raster = "bench_streams_raster"
tools.r_stream_extract(elevation="elevation", accumulation=accumulation_raster, stream_raster=stream_raster, threshold=20)
