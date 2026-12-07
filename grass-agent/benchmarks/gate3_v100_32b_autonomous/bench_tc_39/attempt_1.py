from grass.tools import Tools
tools = Tools()

# Inspect the lakes raster to get its data type and resolution
# describe_raster(map_name="lakes")

# Get the manual card for r.to.vect to convert raster to vector
# get_manual_card(module_name="r.to.vect")

# Get the manual card for v.buffer to buffer vector polygons
# get_manual_card(module_name="v.buffer")

# Get the manual card for v.to.rast to convert vector back to raster
# get_manual_card(module_name="v.to.rast")

# Assuming lakes is a FCELL/DCELL raster, convert it to vector
tools.r_to_vect(input="lakes", output="lakes_vector", type="area", overwrite=True)

# Create a 100-meter buffer around the lakes vector
tools.v_buffer(input="lakes_vector", output="bench_lake_buffer", distance="100", overwrite=True)

# Rasterize the buffered lakes vector
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", use="val", overwrite=True)
