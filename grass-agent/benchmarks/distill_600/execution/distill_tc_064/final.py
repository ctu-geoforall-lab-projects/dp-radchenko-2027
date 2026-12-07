from grass.tools import Tools
tools = Tools()

# Copy input maps to working maps, replacing any leftovers from earlier runs
tools.g_copy(vector="firestations@PERMANENT,distill_fire_to_roads", overwrite=True)
tools.g_copy(vector="roadsmajor@PERMANENT,distill_roads_with_azimuth", overwrite=True)

# Add the required double-precision attribute columns
tools.v_db_addcolumn(
    map="distill_fire_to_roads",
    columns="dist_road_m double precision",
)
tools.v_db_addcolumn(
    map="distill_roads_with_azimuth",
    columns="line_azim double precision",
)

# Populate line azimuth (degrees) of each road line,
# allowing v.to.db to write into the existing column
tools.v_to_db(
    map="distill_roads_with_azimuth",
    type="line",
    option="azimuth",
    columns="line_azim",
    units="degrees",
    overwrite=True,
)

# Distance in meters from each fire station to the nearest road
tools.v_distance(
    **{
        "from": "distill_fire_to_roads",
        "from_type": "point",
        "to": "distill_roads_with_azimuth",
        "to_type": "line",
        "upload": "dist",
        "column": "dist_road_m",
        "overwrite": True,
    }
)
