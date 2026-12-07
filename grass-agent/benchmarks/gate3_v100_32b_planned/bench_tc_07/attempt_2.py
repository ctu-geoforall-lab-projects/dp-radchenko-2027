from grass.tools import Tools
tools = Tools()
import grass.script as gs

# Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary", extent="input", flags="o")

# Convert vector boundary to raster
with gs.RegionManager():
    tools.g_region(vector="boundary", res=10, flags="a")
    tools.v_to_rast(input="boundary", output="boundary_raster", use="val", value=1)

# Create a 50-meter buffer around the boundary raster
with gs.RegionManager():
    tools.g_region(raster="elevation", flags="p")
    tools.r_buffer(input="boundary_raster", output="boundary_buffer", distances=50, units="meters")

# Convert the buffered raster back to vector
tools.r_to_vect(input="boundary_buffer", output="boundary_buffer_vector", type="area", flags="c")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(map="boundary_buffer_vector", raster="elevation", column_prefix="elev", method="average")

# Rename the output vector map with statistics
tools.g_rename(vector="boundary_buffer_vector,bench_boundary_buffer")
