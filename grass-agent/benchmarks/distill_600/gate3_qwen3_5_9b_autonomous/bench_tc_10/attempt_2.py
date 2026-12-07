from grass.tools import Tools
import grass.script
with grass.script.RegionManager():
    tools = Tools()
    tools.g_region(vector="boundary_region")
    tools.v_overlay(ainput="geology", binput="boundary_region", operator="and", output="bench_geology_clipped", flags="-t")
