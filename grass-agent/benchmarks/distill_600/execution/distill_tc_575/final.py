from grass.tools import Tools
tools = Tools()

# Copy the firestations vector points to a new map
tools.g_copy(vector="firestations,distill_firestations_near_majroad")

# Add the two new attribute columns
tools.v_db_addcolumn(
    map="distill_firestations_near_majroad",
    columns="near_cat integer,dist_m double precision",
)

# Compute distance and nearest road category, uploading into the new columns
tools.v_distance(
    **{
        "from": "distill_firestations_near_majroad",
        "to": "roadsmajor",
        "upload": ["dist", "cat"],
        "column": ["dist_m", "near_cat"],
    }
)
