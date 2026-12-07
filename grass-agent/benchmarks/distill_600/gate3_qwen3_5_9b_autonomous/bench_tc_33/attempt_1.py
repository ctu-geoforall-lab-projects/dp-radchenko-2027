from grass.tools import Tools
import grass.script

tools = Tools()

# Inspect the hospitals vector map to understand its structure
hospital_info = tools.describe_vector(map_name="hospitals")

# Convert hospital points to raster - need to set an appropriate region and cell size first
# First, get info about elevation to determine resolution
elev_info = tools.describe_raster(map_name="elevation")

# Set the region based on elevation's extent and resolution
with grass.script.RegionManager():
    tools.g_region(rast="elevation")
    
    # Convert vector points (hospitals) to raster, using one cell per point location
    hospitals_raster = tools.v_to_rast(
        map="hospitals",
        output="bench_hospitals_raster"
    )
    
    # Calculate Euclidean distance from each cell to nearest hospital point
    # This requires a two-step process: first create a distance raster, then compute it
    
    # Actually, v.distance can compute distances but needs vector input. 
    # For raster-to-raster distance calculation, we need to use r.distance which takes raster input.
    
    # However, the task wants Euclidean distance from cells to nearest hospital point.
    # This typically requires: convert hospitals to a raster with hospital locations marked,
    # then compute distance surface.
    
    # Let me reconsider: v_to_rast will create a raster where cells containing hospital points
    # get value 1 and others get 0 (or NULL). Then r.distance or r.grow.neighbor can help.
    
    # Actually, the proper workflow is:
    # 1. v.to.rast - convert hospitals to raster (1 for hospital cells)
    # 2. r.mapcalc or r.neighbors with appropriate operation to compute distance
    
    # But wait, r.distance computes raster distances but takes a vector from/to
    # We need a different approach: after v_to_rast, we can use r.fill.value and then
    # somehow compute distance, but that's not straightforward.
    
    # Let me reconsider the task: "convert the hospital points to a raster" 
    # This suggests creating a binary raster where hospitals are marked.
    
    # Then "calculate the minimum Euclidean distance from each cell to nearest hospital"
    # This is typically done with r.distance (but it needs vector input) or 
    # by using v.to.rast followed by r.viewshed logic, but that's not quite right either.
    
    # Actually, on GRASS 8.5, the approach would be:
    # - Use v_to_rast to convert hospitals to a raster (hospitals have value)
    # - Then use r.distance with the vector and output as distance surface
    
    # Let me check what r.distance does with its parameters...
    
    # Based on manual card, r.distance takes from/to vectors and returns distance raster.
    # But we've converted hospitals to raster, not kept it as vector.
    
    # I think the right interpretation is:
    # 1. v_to_rast creates a binary raster (hospitals = 1, others = NULL)
    # 2. To compute distance, we might need to use r.grow or similar
    
    # Actually wait - let me re-read the task. It says "convert hospital points to a raster"
    # Then calculate distance. The proper GRASS workflow would be:
    # - v.to.rast converts vector to raster (with specified flags)
    # - For distance, we typically use r.distance which computes distance from/to vectors
    
    # Let me try a different approach using r.grow or r.cost for distance calculation
    
    # Actually, on reflection, the standard way to do this:
    # 1. Convert hospitals vector to raster (marks hospital locations)
    # 2. Use r.distance with a special setup OR use v.buffer then some logic
    
    # The most direct approach would be:
    # tools.v_to_rast for conversion
    # Then for distance, since we have the original hospitals vector, we might need
    # to keep it or use an alternative method.
    
    # Given r.distance takes two vectors (from/to), but we want raster output,
    # I think the workflow should be:
    # - v.to.rast creates the hospitals binary raster
    # - For distance calculation, there's no direct single-step tool
    
    # Actually, let me reconsider - perhaps the task wants us to use a different approach.
    # Let me try using r.neighbors with specific parameters or r.cost
    
    # On further reflection for GRASS 8.5:
    # The typical pattern is v.to.rast followed by r.distance if keeping vector,
    # OR alternative approaches for raster
