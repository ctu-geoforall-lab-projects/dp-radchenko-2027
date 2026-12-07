from grass.tools import Tools
tools = Tools()

# Add a new column for distance in the schools vector map
tools.v_db_addcolumn(map="schools@PERMANENT", columns="dist double precision")

# Calculate the nearest hospital for each school
tools.v_distance(from="schools@PERMANENT", from_layer="1", to="hospitals@PERMANENT", to_layer="1", output="bench_schools_distance", upload="dist", column="dist", to_column="cat")

# Optionally, you can inspect the results
# result = tools.v_info(map="bench_schools_distance")
# print(result)
