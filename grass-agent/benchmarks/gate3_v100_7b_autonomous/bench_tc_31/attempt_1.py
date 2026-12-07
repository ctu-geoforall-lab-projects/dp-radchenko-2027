from grass.tools import Tools
tools = Tools()
tools.v_buffer(input="hospitals", output="bench_hospitals_hull", type="point", distance="2000", units="meters")
