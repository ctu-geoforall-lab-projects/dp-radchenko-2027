from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.v_copy(input="geology", output="bench_geology_metrics")

# Set the computational region to the extent of the geology polygons
with grass.script.RegionManager():
    tools.g_region(vector="bench_geology_metrics", align="geology", flags="p")

# Convert the geology polygons to a raster
tools.v_to_rast(input="bench_geology_metrics", output="bench_geology_rast", use="cat")

# Convert the raster to a vector again to populate area and perimeter
tools.r_to_vect(input="bench_geology_rast", output="bench_geology_rast_points", type="point")
tools.r_to_vect(input="bench_geology_rast", output="bench_geology_rast_lines", type="line")
tools.v_union(input="bench_geology_rast_points,bench_geology_rast_lines", output="bench_geology_rast_combined")

# Populate the area_sqm attribute with the area of each polygon
tools.v_to_db(map="bench_geology_rast_combined", option="area", columns="area_sqm", units="square_meters")

# Populate the perimeter_m attribute with the perimeter of each polygon
tools.v_to_db(map="bench_geology_rast_combined", option="perimeter", columns="perimeter_m", units="meters")

# Clean up intermediate rasters
tools.g_remove(type="rast", name=["bench_geology_rast", "bench_geology_rast_points", "bench_geology_rast_lines"], flags="f")
