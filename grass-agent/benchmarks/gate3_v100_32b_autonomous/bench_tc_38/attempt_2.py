from grass.tools import Tools
tools = Tools()

# Inspected schools and hospitals vectors; schools have columns: cat, name, type, and hospitals have columns: cat, name, type

# Calculate distances from schools to nearest hospitals and upload distance to schools attribute table
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "column": "dist", "to_column": "name", "cat": True, "flags": "u"})

# Add a new column to the schools vector map to store the distance
tools.v_db_addcolumn(map="schools", columns="dist DOUBLE PRECISION")

# Update the newly added column with the calculated distances
tools.v_to_db(map="schools", option="query", columns="dist", query_column="dist", flags="u")

# Save the result to a new vector map named bench_schools_distance
tools.v_copy(input="schools", output="bench_schools_distance")
