from grass.tools import Tools
tools = Tools()
import grass.script

# Clean the road network by breaking lines and removing duplicates
with grass.script.RegionManager():
    tools.g_region(vector="roadsmajor")
    tools.v_clean(input="roadsmajor", tool="break,rmdupl", threshold="0,0", output="roadsmajor_clean1")

# Snap nodes with a 1-meter threshold
with grass.script.RegionManager():
    tools.g_region(vector="roadsmajor_clean1")
    tools.v_clean(input="roadsmajor_clean1", tool="snap", threshold="1", output="bench_roads_clean")
