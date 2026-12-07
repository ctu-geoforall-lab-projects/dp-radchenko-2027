from grass.tools import Tools
import grass.script as gs

tools = Tools()

# 1. Prepare schools data with attributes if needed, ensure columns exist
schools_map = "schools"
hospitals_map = "hospitals"

# 2. v.distance to find nearest hospital for each school
tools.v_distance(
    from_=schools_map,
    to=hospitals_map,
    upload="cat",
    column="dist"
)

# 3. Add 'dist' column if it does not exist (v.db.addcolumn needs to be called before v.distance or after? Actually v.distance uploads to a column named 'dist'. If column doesn't exist, v.db.addcolumn must be called first.)
# Re-ordering steps: First ensure the column exists using v.db.addcolumn.

# Check if dist column already exists by attempting a simple query or relying on v.distance behavior (it creates table or fails). 
# The example in docstring shows: "v.db.addcolumn myroads columns="slope double precision""
# Then v.info.
# However, the task specifically says: "record the distance in a column named dist".
# v.distance uploads 'dist' into an existing column? No, usually v.distance creates the upload output to stdout or requires the column to exist if uploading to a map's attribute table? 
# Looking at v.distance API: "The upload column(s) must already exist. Create one with v.db.addcolumn."
# Therefore, we MUST call v.db.addcolumn first to create the 'dist' column.

tools.v_db_addcolumn(
    map=schools_map,
    columns="dist double precision"
)

# Now run v.distance
tools.v_distance(
    from_=schools_map,
    to=hospitals_map,
    upload="cat",
    column="dist"
)
