from grass.tools import Tools
import grass.script as gs

tools = Tools()

schools_map = "schools"
hospitals_map = "hospitals"

# Create the 'dist' column first because v.distance requires it to exist before uploading data.
tools.v_db_addcolumn(map=schools_map, columns="dist double precision")

# Run v.distance using correct parameter names (from and to, not from_ and to_)
tools.v_distance(from=schools_map, to=hospitals_map, upload="dist", column="dist")
