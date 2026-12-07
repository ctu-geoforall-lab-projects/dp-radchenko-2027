from grass.tools import Tools
import grass.script as gs

tools = Tools()

# Step 1: Calculate area for all polygons in the vector map 'geology' using v.area
# This will create a new field (usually named 'area') or update an existing one if specified.
# We use output='geology' to update the input map in place with the calculated area.
tools.v_area(input="geology", output="geology")

# Step 2: Use v.to.db to ensure the 'area' column is populated correctly and formatted as a double if needed.
