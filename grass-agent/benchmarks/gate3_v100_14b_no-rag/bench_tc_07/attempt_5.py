from grass.tools import Tools
tools = Tools()

# Import the boundary shapefile
tools.v_import(input="boundary.shp", output="boundary_region")

# Create a 50-meter buffer around the boundary region
tools.v_buffer(input="boundary_region", output="boundary_buffer", distance="50")

# Add a table to the vector map
tools.v_db_addtable(map="boundary_buffer")

# Calculate mean elevation for each buffered polygon
tools.v_rast_stats(raster="elevation", map="boundary_buffer", method="average", column_prefix="mean_elev")

# Export the buffered polygons with the statistics to bench_boundary_buffer
tools.v_out_ogr(input="boundary_buffer", output="bench_boundary_buffer", format="ESRI_Shapefile")
