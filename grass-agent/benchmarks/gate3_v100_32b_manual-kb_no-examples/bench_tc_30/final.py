from grass.tools import Tools
tools = Tools()

# Import necessary modules
import grass.script

# Step 1: Extract geology polygons that have a non-null GEO_NAME
# Use v.extract with a WHERE condition to filter polygons with non-null GEO_NAME
tools.v_extract(input="geology", output="bench_named_geology", type="area", where="GEO_NAME IS NOT NULL")
