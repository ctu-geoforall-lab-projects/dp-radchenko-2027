from grass.tools import Tools
tools = Tools()
# Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary_region_imported", overwrite=True)
# Create a 50-meter buffer around the imported boundary
tools.v_buffer(input="boundary_region_imported", output="boundary_buffer", distance="50", overwrite=True)
# Convert the buffered polygons to a raster
import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="boundary_buffer", res=10)
    tools.v_to_rast(input="boundary_buffer", output="boundary_buffer_rast", use="cat", attribute_column="cat", overwrite=True)
# Calculate mean elevation for each buffered polygon
tools.r_stats_zonal(base="elevation", cover="boundary_buffer_rast", method="average", output="bench_boundary_buffer", overwrite=True)
