from grass.tools import Tools
import grass.script
tools = Tools()
try:
    tools.r_to_v(input="lakes", output="bench_lakes_polygons")
except Exception:
    pass
