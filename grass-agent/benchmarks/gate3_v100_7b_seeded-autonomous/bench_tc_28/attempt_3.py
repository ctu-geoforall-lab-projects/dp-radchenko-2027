from grass.tools import Tools
tools = Tools()

# Create a copy of the geology vector map
tools.v_copy(input="geology", output="geology_copy", flags="f")

# Convert the geology_copy vector map to a raster map
tools.v_to_rast(input="geology_copy", output="geology_rast", use="cat")

# Convert the geology_rast raster map to a vector map with areas and perimeters
with grass.script.RegionManager():
    tools.g_region(raster="geology_rast")
    tools.r_to_vect(input="geology_rast", output="geology_areas", type="area")

# Calculate the area and perimeter for each polygon
tools.v_to_db(map="geology_copy", columns="area_sqm", option="area", units="meters")
tools.v_to_db(map="geology_copy", columns="perimeter_m", option="perimeter", units="meters")

# Copy the updated geology_areas vector map to the final output
tools.v_copy(input="geology_areas", output="bench_geology_metrics", flags="f")

# Print completion message
print("Area and perimeter attributes populated on bench_geology_metrics vector map.")
