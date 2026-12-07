from grass.tools import Tools
tools = Tools()

# Check if the schools vector map exists
if not tools.g_list(type="vector", pattern="schools"):
    raise Exception("Vector map 'schools' not found in current mapset")

# Add a column for distance in the schools vector map
tools.v_db_addcolumn(map="schools", columns="dist double precision")

# Calculate the distance from schools to hospitals and upload the distance to the schools map
tools.v_distance(**{"from": "schools", "to": "hospitals", "upload": "dist"})

# Save the result to a new vector map
tools.v_out_ogr(input="schools", output="bench_schools_distance", format="ESRI_Shapefile")
