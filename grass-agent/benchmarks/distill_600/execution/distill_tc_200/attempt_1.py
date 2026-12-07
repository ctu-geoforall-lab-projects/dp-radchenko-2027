from grass.tools import Tools
tools = Tools()

# Copy schools points to a new working vector map
tools.g_copy(vector="schools,distill_schools_dist_to_fire", overwrite=True)

# Add a double precision column to hold the distance to nearest fire station
tools.v_db_addcolumn(
    map="distill_schools_dist_to_fire",
    columns="dist_fire_m double precision",
)

# Populate the column with the distance (map units = meters in this project)
# from each school point to the nearest firestation feature
tools.v_distance(
    **{"from": "distill_schools_dist_to_fire"},
    to="firestations",
    upload="dist",
    column="dist_fire_m",
)
