from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: v.distance to find the nearest hospital for each school and calculate the distance
with grass.script.RegionManager():
    tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "column": "dist"})

# Step 2: v.db.addcolumn to add the 'dist' column to the schools map
tools.v_db_addcolumn(map="schools", columns="dist double precision")

# Step 3: Copy the result to the desired output map name (bench_schools_distance)
tools.g_copy_vector(input="schools", output="bench_schools_distance")
