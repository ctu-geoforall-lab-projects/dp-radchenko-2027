from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.v_dissolve(input="geology", column="GEO_NAME", output="bench_geology_dissolved")
