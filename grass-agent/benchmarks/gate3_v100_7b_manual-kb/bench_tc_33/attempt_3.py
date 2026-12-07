from grass.tools import Tools
tools = Tools()

# Convert hospital points to a raster
with grass.script.RegionManager():
    tools.v_to_rast(input="hospitals", output="bench_hospitals_raster", use="cat", type="point")

# Clean the hospital raster
cleaned_raster = tools.v_clean(input="bench_hospitals_raster", output="clean_hospitals", tool="snap", threshold=0)

# Calculate the minimum Euclidean distance from each cell to the nearest hospital
tools.r_grow_distance(input=cleaned_raster, distance="bench_distance", metric="euclidean")
