from grass.tools import Tools
import grass.script

tools = Tools()

# Create input variables for clarity (avoiding 'from' keyword)
lakes_input = "lakes"
buffered_output = "bench_lake_buffer"
rasterized_output = "bench_lake_buffer_raster"

with grass.script.RegionManager():
    # Step 1: Convert raster lakes to vector polygons
    tools.r_to_vect(input=lakes_input, output=buffered_output, type="area")
    
    # Step 2: Create 100-meter buffer around lake polygons using the correct parameter 'distance'
    tools.v_buffer(
        input=buffered_output,
        distance=100,
        output=buffered_output
    )
    
    # Step 3: Rasterize the buffered vector layer.
    # The 'use' parameter is mandatory for v.to.rast and can be omitted only if specific conditions are met (which are not the case here).
    tools.v_to_rast(
        input=buffered_output,
        output=rasterized_output,
        type="area",
        use="cat"
    )
