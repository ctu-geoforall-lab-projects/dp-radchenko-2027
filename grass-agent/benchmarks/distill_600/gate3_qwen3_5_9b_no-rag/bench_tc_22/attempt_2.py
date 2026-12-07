from grass.tools import Tools
import grass.script

tools = Tools()

# Ensure we are working with the correct region covering the data
with grass.script.RegionManager():
    tools.g_region(map="boundary_region")

# Extract vector named features from roadsmajor vector into bench_named_roads
tools.v_extract(
    input="roadsmajor",
    columns=("name",),
    output="bench_named_roads"
)
