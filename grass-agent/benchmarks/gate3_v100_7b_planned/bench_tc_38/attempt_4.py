from grass.tools import Tools
tools = Tools()

# Add a new column to the 'schools' vector map to store the distance
tools.v_db_addcolumn(map="schools", columns="dist double precision")

# Find the nearest hospital for each school and record the distance
tools.v_distance(from="schools", from_layer="1", from_type="point", 
                to="hospitals", to_layer="1", to_type="point", 
                output="schools_to_hospitals", upload="dist", column="dist")
