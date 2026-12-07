from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="schools,zipcodes")
    tools.v_voronoi(input="schools", output="distill_schools_voronoi")
    tools.v_overlay(
        ainput="distill_schools_voronoi",
        atype="area",
        binput="zipcodes",
        btype="area",
        operator="and",
        output="distill_schools_zipcode_zones",
    )
