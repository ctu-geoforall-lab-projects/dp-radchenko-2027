from grass.tools import Tools
tools = Tools()

# Set the computational region to the extent of the elevation raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="p")

# Convert the geology raster to a vector map
tools.r_to_vect(input="geology", output="geology_vector", type="area")

# Clean the vector map to ensure proper topology
tools.v_clean(input="geology_vector", output="geology_vector_cleaned", tool="break,rmdupl", threshold=0)

# Calculate statistics for the elevation raster within the cleaned geology vector polygons
tools.v_rast_stats(map="geology_vector_cleaned", raster="elevation", column_prefix="elev", method="average")

# Save the resulting vector map with the elevation statistics
tools.g_rename_vector(name="geology_vector_cleaned", new="bench_geology_elevation")
