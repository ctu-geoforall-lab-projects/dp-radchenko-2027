from grass.tools import Tools
tools = Tools()
import grass.script as gs

# Import boundary.shp as a vector map
tools.v_import(input="boundary.shp", output="boundary_vector", extent="input", flags="o")

# Create a 50-meter buffer around the boundary vector
with gs.RegionManager():
    tools.g_region(raster="elevation", flags="ap")
    tools.r_buffer(input="boundary_vector", output="boundary_buffer", distances=50, units="meters")

# Convert the buffered raster to a vector map
tools.r_to_vect(input="boundary_buffer", output="boundary_buffer_vector", type="area", flags="v")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(map="boundary_buffer_vector", raster="elevation", column_prefix="elev", method="average")

# Output the buffered polygons with the statistics to bench_boundary_buffer
tools.v_copy(input="boundary_buffer_vector", output="bench_boundary_buffer")
