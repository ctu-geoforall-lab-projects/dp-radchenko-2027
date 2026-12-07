from grass.tools import Tools
tools = Tools()
tools.v_select(ainput="roadsmajor", binput="census", output="bench_named_roads", operator="overlap")
