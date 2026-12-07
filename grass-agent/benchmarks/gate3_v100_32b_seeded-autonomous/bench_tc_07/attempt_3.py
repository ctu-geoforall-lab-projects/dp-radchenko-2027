from grass.tools import Tools
tools = Tools()
import grass.script as gs

# Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary_imported")

# Buffer the imported boundary vector
with gs.RegionManager():
    tools.g_region(vector="boundary_imported", res=10)
    tools.v_buffer(input="boundary_imported", output="boundary_buffer", distances=50, units="meters")

# Convert the buffered vector to raster
tools.v_to_rast(input="boundary_buffer", output="boundary_buffer_raster", use="value", value=1, type="area")

# Calculate mean elevation within each buffered polygon
tools.v_rast_stats(map="boundary_buffer", raster="elevation", column_prefix="elev", method="average")

# Rename the mean elevation column for clarity
tools.v_db_renamecolumn(map="boundary_buffer", column="elev_average,elev_mean")

# Save the final vector map with statistics
tools.v_copy(input="boundary_buffer", output="bench_boundary_buffer")
