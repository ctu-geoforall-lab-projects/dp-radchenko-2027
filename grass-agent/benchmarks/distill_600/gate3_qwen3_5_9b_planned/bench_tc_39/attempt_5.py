from grass.tools import Tools
import grass.script

tools = Tools()

lakes_input = "lakes"
buffered_output = "bench_lake_buffer"
rasterized_output = "bench_lake_buffer_raster"

with grass.script.RegionManager():
    # Step 1: Convert raster lakes to vector polygons (use unique intermediate name)
    tools.r_to_vect(input=lakes_input, output=buffered_output, type="area", overwrite=True)
    
    # Step 2: Create 100-meter buffer. 
    # Use a different name for the output so it is not used as its own input in v.to.rast immediately below.
    # Note: The intermediate vector 'bench_lake_buffer' will be rasterized in step 3, which consumes it.
    tools.v_buffer(
        input=buffered_output,
        distance=100,
        output=f"{buffered_output}_buf",
        overwrite=True
    )
    
    # Step 3: Rasterize the intermediate buffer directly to the final raster name
    # v.to.rast requires the 'use' parameter to specify how to handle values from input features.
    tools.v_to_rast(
        input=f"{buffered_output}_buf",
        output=rasterized_output,
        type="area",
        use="cat",
        overwrite=True
    )
