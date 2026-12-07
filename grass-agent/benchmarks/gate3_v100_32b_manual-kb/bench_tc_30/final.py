from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Extract geology polygons with a non-null GEO_NAME
with grass.script.RegionManager():
    tools.g_region(vector="geology", flags="p")
    tools.v_extract(input="geology", output="bench_named_geology", type="area", where="GEO_NAME IS NOT NULL")
