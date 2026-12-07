from grass.tools import Tools
tools = Tools()

# Calculate the mean elevation for each geology polygon
tools.v_rast_stats(map="geology", raster="elevation", method="average", column_prefix="elev")

# Save the result to a new vector map
tools.v_copy(input="geology", output="bench_geology_elevation")
