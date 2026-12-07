from grass.tools import Tools
tools = Tools()

# Import boundary.shp
tools.v_import(input="boundary.shp", output="boundary_region")

# Create a 50-meter buffer around the boundary
tools.v_buffer(input="boundary_region", output="boundary_buffer", distance="50")

# Calculate mean elevation for each buffered polygon
with grass.script.RegionManager():
    tools.g_region(rast="elevation")
    tools.v_to_rast(input="boundary_buffer", output="boundary_rast", use="cat", method="cat")
    tools.r_mapcalc(expression="buffer_elevation = mean(elevation * boundary_rast)")

# Write the buffered polygons with the statistics to bench_boundary_buffer
tools.v_out_ogr(input="boundary_buffer", output="bench_boundary_buffer", format="ESRI_Shapefile", layer="bench_boundary_buffer")
