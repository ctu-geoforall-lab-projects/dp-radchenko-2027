from grass.tools import Tools
tools = Tools()
tools.v_hull(input="hospitals", output="bench_hospitals_hull", options="outer")
