from grass.tools import Tools
tools = Tools()

# Calculate univariate statistics from elevation raster based on geology vector
tools.v_rast_stats(map="geology", raster="elevation", column_prefix="elev", method="average", type="area", flags="c")

# Write the polygons with the statistic to bench_geology_elevation
tools.v_copy(input="geology", output="bench_geology_elevation")

# Copy the attributes to the new vector map
tools.db_copy(from_table="geology", to_table="bench_geology_elevation")
