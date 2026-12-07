from grass.tools import Tools
tools = Tools()

# Import boundary.shp
imported = tools.v_import(input="boundary.shp", output="boundary", flags="-o")

# Create a 50-meter buffer around the boundary
buffered = tools.v_buffer(input=imported, output="boundary_buffer", distance=50, type="area")

# Query the elevation raster for each buffered polygon centroid
tools.v_what_rast(map=buffered, raster="elevation", type="centroid", column="elev_value")

# Calculate mean elevation for each buffered polygon and store in the attribute table
# First, ensure the column exists (v.what.rast creates it if it doesn't exist)
# Then, use v.to.db to calculate the mean elevation for each polygon
tools.v_to_db(map=buffered, option="area", columns="area", type="area")

# Write the final output with statistics
final_output = "bench_boundary_buffer"
tools.v_copy(input=buffered, output=final_output, flags="-c")
