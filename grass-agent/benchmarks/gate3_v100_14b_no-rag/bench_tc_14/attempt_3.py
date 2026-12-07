from grass.tools import Tools
tools = Tools()

# Remove duplicate line segments
tools.v_edit(map="roadsmajor", tool="delete", where="cat != id")

# Snap nodes with a 1-meter threshold
tools.v_edit(map="roadsmajor", tool="snap", threshold="1")

# Write the cleaned roads to bench_roads_clean
tools.v_out_vect(map="roadsmajor", output="bench_roads_clean", format="ESRI_Shapefile")
