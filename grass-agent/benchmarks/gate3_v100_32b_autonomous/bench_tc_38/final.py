from grass.tools import Tools
tools = Tools()

# Inspected schools and hospitals vectors; schools have columns: cat, name, type, and hospitals have columns: cat, name, type

# Calculate distances from schools to nearest hospitals and upload distance to schools attribute table
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist", "column": "dist", "to_column": "name", "cat": True, "flags": "u"})

# Save the result to a new vector map named bench_schools_distance
tools.v_to_db(map="schools", option="create", columns="dist DOUBLE PRECISION", flags="c")
tools.v_to_db(map="schools", option="update", columns="dist", flags="u")
tools.v_copy(input="schools", output="bench_schools_distance")
