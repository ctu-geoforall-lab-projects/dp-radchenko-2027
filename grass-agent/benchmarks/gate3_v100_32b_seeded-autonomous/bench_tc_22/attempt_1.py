from grass.tools import Tools
tools = Tools()
tools.v_extract(input="roadsmajor", where="ROAD_NAME = 'Bench Road'", output="bench_named_roads")
