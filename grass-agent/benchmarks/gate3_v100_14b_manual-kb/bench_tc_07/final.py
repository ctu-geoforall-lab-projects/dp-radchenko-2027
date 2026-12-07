from grass.tools import Tools
tools = Tools()

# Import the boundary shapefile
tools.v_import(input="boundary.shp", output="boundary")

# Create a 50-meter buffer around the boundary
tools.v_buffer(input="boundary", output="boundary_buffer", distances=50, units="meters")

# Convert the buffered boundary to a raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_to_vect(input="boundary_buffer", output="boundary_buffer_rast", type="area")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(map="boundary_buffer_rast", raster="elevation", column_prefix="elev", method="average")

# Export the buffered polygons with the statistics to bench_boundary_buffer
tools.v_out_ogr(input="boundary_buffer_rast", output="bench_boundary_buffer", format="ESRI_Shapefile")
