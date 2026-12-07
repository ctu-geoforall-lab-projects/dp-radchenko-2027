from grass.tools import Tools
tools = Tools()
tools.v_select(ainput="roadsmajor", atype="line", output="bench_named_roads", where="name IS NOT NULL")
