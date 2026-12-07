from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="firestations")
    tools.v_voronoi(input="firestations", output="distill_firestations_voronoi")
