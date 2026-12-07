from grass.tools import Tools
tools = Tools()
tools.describe_raster(map_name="lakes")
tools.get_manual_card(module_name="r.to.vect")

{"name": "describe_raster", "arguments": {"map_name": "lakes"}}
{"name": "get_manual_card", "arguments": {"module_name": "r.to.vect"}}

from grass.tools import Tools
tools = Tools()
tools.r_to_vect(input="lakes", output="bench_lakes_polygons", type="area", flags="v")
