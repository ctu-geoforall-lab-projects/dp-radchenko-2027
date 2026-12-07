from grass.tools import Tools
tools = Tools()

# Copy input maps to working maps, overwriting any previous results
tools.g_copy(vector="firestations@PERMANENT,distill_fire_to_roads", overwrite=True)
tools.g_copy(vector="roadsmajor@PERMANENT,distill_roads_with_azimuth", overwrite=True)

# Add attribute columns
tools.v_db_addcolumn(
    map="distill_fire_to_roads",
    columns="dist_road_m double precision",
)
tools.v_db_addcolumn(
    map="distill_roads_with_azimuth",
    columns="line_azim double precision",
)

# Populate azimuth of each road line
tools.v_to_db(
    map="distill_roads_with_azimuth",
    type="line",
    option="azimuth",
    columns="line_azim",
)

# Distance in meters from each fire station to nearest road
tools.v_distance(
    **{
        "from": "distill_fire_to_roads",
        "to": "distill_roads_with_azimuth",
        "upload": "dist",
        "column": "dist_road_m",
    }
)
