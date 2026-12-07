from grass.tools import Tools
tools = Tools()
import grass.script as gs

# Import boundary.shp as a vector map
tools.v_import(input="boundary.shp", output="boundary_vector", extent="input", flags="o")

# Create a 50-meter buffer around the boundary vector
with gs.RegionManager():
    tools.g_region(raster="elevation", flags="ap")
    tools.v_buffer(input="boundary_vector", output="boundary_buffer", distances="50", units="meters")

# Convert the buffered vector to a raster map
with gs.RegionManager():
    tools.g_region(vector="boundary_buffer", flags="ap", res=10)
    tools.v_to_rast(input="boundary_buffer", output="boundary_buffer_raster", use="val", value=1, type="area")

# Convert the buffered raster back to a vector map
tools.r_to_vect(input="boundary_buffer_raster", output="boundary_buffer_vector", type="area", flags="v")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(map="boundary_buffer_vector", raster="elevation", column_prefix="elev", method="average")

# Output the buffered polygons with the statistics to bench_boundary_buffer
tools.v_out_ogr(input="boundary_buffer_vector", output="bench_boundary_buffer.shp", format="ESRI_Shapefile")
