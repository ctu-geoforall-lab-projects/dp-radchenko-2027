from grass.tools import Tools
tools = Tools()
import grass.script as gs

# Import boundary.shp as a vector map
tools.v_import(input="boundary.shp", output="boundary_vector", extent="input", flags="o")

# Create a 50-meter buffer around the boundary vector
with gs.RegionManager():
    tools.g_region(raster="elevation", flags="ap")
    tools.v_buffer(input="boundary_vector", output="boundary_buffer", distance=50, type="area")

# Ensure the buffer has a table connected
tools.v_db_addtable(map="boundary_buffer", columns="cat integer")

# Add a column for the mean elevation statistics
tools.v_db_addcolumn(map="boundary_buffer", columns="elev_average double precision")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(map="boundary_buffer", raster="elevation", column_prefix="elev", method="average")

# Output the buffered polygons with the statistics to bench_boundary_buffer
tools.v_out_ogr(input="boundary_buffer", output="bench_boundary_buffer.shp", format="ESRI_Shapefile")
