from grass.tools import Tools
tools = Tools()
import grass.script

schools = "schools"
hospitals = "hospitals"
output_map = "bench_schools_distance"

with grass.script.RegionManager():
    result = tools.v_distance(
        from_=schools,
        to=hospitals,
        upload="dist",
        output=output_map
    )
