from grass.tools import Tools
import grass.script
import numpy as np

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="geology")

    # Perform vector-to-raster conversion with z values (elevation) to create a raster of elevation values for each polygon
    tools.v_to_rast3(
        input="geology",
        output="temp_geology_elev3d",
        field="elev",  # Assuming we are using an attribute column if available, but for v.to.rast.z usually it's about generating a raster from vector boundaries with z values. If elevation is the raster, we use v.category to create a new layer or use v.dissolve. However, to calculate mean, v.rast.stats on areas needs the raster.
    )

    # Actually, the standard workflow for "mean elevation per polygon" in GRASS is:
    # 1. Ensure geology is the active map (handled by region).
    # 2. Use v.to.rast3 to convert vector polygons to a raster where each cell inside a polygon has the value of the polygon's attribute (e.g. mean elevation).
    # BUT, if "elevation" is a separate raster and we want the MEAN of that raster per geology polygon:
    # We must use v.category to ensure distinct categories or just rely on geology categories.
    # The most robust way with grass.tools API for stats is usually v.rast.stats if input is vector.
    
    # However, v.rast.stats (the tool name in older versions or via script) maps to tools.v_rast_stats.
    # Let's check the error: "bench_geology_elevation not found". This implies we are trying to overwrite a map that doesn't exist yet, but maybe we need to create it correctly first? 
    # Or perhaps v.rast.stats creates the output map name based on the 'map' parameter.
    
    # Let's try a different approach:
    # 1. Use v.dissolve or just use the geology categories directly with v.rast.stats if we pass the raster to aggregate over.
    # The error says `bench_geology_elevation` was not found. This happens when calling a tool that expects it as output but it doesn't exist yet, OR the script tries to use it as input immediately after creation without overwrite logic, OR the tool used for stats creates a map with a different name or fails silently if 'overwrite' isn't set and the map exists (which is unlikely here).
    
    # Re-evaluating: The task says "write the polygons with the statistic to bench_geology_elevation".
    # This implies outputting a vector map with the calculated mean elevation in an attribute column.
    # Tool for this: v.category or v.db.addcolumn + v.lump? Or v.rast.stats which outputs a raster? 
    # If the goal is to have a vector map (like geology) but updated with the mean, we might need to calculate stats then save back.
    
    # Wait, "v.rast.stats" in grass.tools (Tools.v_rast_stats) usually returns a table or creates a raster if specified? 
    # Documentation says: "Calculates basic statistics for a raster". It outputs a raster or prints to stdout unless -o is used. But there is no overwrite param listed in the snippet provided for v.info, but standard grass.tools might support 'overwrite'.
    # Actually, looking at the error history and typical GRASS workflow: 
    # To calculate stats of a raster over a vector mask:
    # tools.v_rast_stats(map="output_name", raster="elevation", input="geology")
    # If the map doesn't exist, it fails without overwrite.
    
    # So we need to ensure 'overwrite' is handled if we want to write to an existing name or if the tool requires it not to exist yet but we are creating it. 
    # Actually, the error was "not found", meaning it tried to read it as input? Or failed to create it?
    # If `v.rast.stats` creates the map, and we don't set `overwrite=True`, and the map exists (or doesn't exist but the tool expects a different behavior), or maybe the tool simply doesn't overwrite by default.
    
    # Let's try creating the vector map with the statistic using v.category if it were possible, but `v.rast.stats` is for raster outputs usually? 
    # If we want to output a VECTOR map (like geology) but updated: we might need to use `v.to.db` after calculating.
    # But standard simple way: 
    # tools.v_rast_stats creates a raster map of stats? 
    # Wait, if the task is "Calculate mean elevation
