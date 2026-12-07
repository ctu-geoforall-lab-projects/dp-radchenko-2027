from grass.tools import Tools
tools = Tools()

# Convert elevation points to vector
elevation_points_vector = "elevation_points_vector"
tools.r_to_vect(input="elevation", output=elevation_points_vector, type="point")

# Calculate statistics for each geology polygon
tools.v_rast_stats(map="boundary_region", raster=elevation_points_vector, column_prefix="elev", method="average", type="area")

# Rename the output column to mean_elevation
tools.v_rename(input="boundary_region", output="boundary_region_with_stats")
tools.v_field(name="boundary_region_with_stats", column="mean_elevation", expression="elev_average")

# Create a new vector map for the result
tools.v_copy(input="boundary_region_with_stats", output="bench_geology_elevation")

# Select only the geology polygons with mean elevation
tools.v_select(input="bench_geology_elevation", output="bench_geology_elevation_filtered", column="mean_elevation > 0")
