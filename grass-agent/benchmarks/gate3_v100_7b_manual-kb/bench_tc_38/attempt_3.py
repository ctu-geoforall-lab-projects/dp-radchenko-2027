from grass.tools import Tools
tools = Tools()

# Step 1: Add the 'dist' column to the 'schools' vector map
tools.v_db_addcolumn(map="schools", columns="dist double precision")

# Step 2: Find the nearest hospital for each school and upload the distance to the 'dist' column
tools.v_distance(**{"from": "schools", "to": "hospitals", "output": "schools_to_hospitals", "upload": "dist", "column": "dist", "flags": "a"})

# Step 3: Create a new vector map 'bench_schools_distance' from the 'schools_to_hospitals' output
tools.v_export(input="schools_to_hospitals", output="bench_schools_distance", format="auto")
