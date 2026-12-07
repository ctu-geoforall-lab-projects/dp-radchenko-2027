from grass.tools import Tools
import grass.script

tools = Tools()

# Create input variables for clarity (avoiding 'from' keyword)
lakes_input = "lakes"
buffered_output = "bench_lake_buffer"
rasterized_output = "bench_lake_buffer_raster"

with grass.script.RegionManager():
    # Step 1: Convert raster lakes to vector polygons
    tools.r_to_vect(input=lakes_input, output=buffered_output, type="area", overwrite=True)
    
    # Step 2: Create 100-meter buffer around lake polygons using the correct parameter 'distance'
    # Using overwrite=True to ensure we can write even if input was already buffered (same name) or if logic repeats.
    tools.v_buffer(
        input=buffered_output,
        distance=100,
        output=buffered_output,
        overwrite=True
    )
    
    # Step 3: Rasterize the buffered vector layer with required 'use' parameter and overwrite flag
    tools.v_to_rast(
        input=buffered_output,
        output=rasterized_output,
        type="area",
        use="cat",
        overwrite=True
    )
