from grass.tools import Tools
tools = Tools()
import grass.script as gs

# Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary", extent="input", flags="o")

# Create a 50-meter buffer around the boundary
with gs.RegionManager():
    tools.g_region(vector="boundary", res=10, flags="a")
    tools.v_buffer(input="boundary", output="boundary_buffer", distance=50, units="meters")

# Convert the buffered vector back to raster
with gs.RegionManager():
    tools.g_region(vector="boundary_buffer", res=10, flags="a")
    tools.v_to_rast(input="boundary_buffer", output="boundary_buffer_raster", use="value", value=1)

# Convert the buffered raster back to vector
tools.r_to_vect(input="boundary_buffer_raster", output="boundary_buffer_vector", type="area", flags="c")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(map="boundary_buffer_vector", raster="elevation", column_prefix="elev", method="average")

# Rename the output vector map with statistics
tools.g_rename(vector="boundary_buffer_vector,bench_boundary_buffer")
