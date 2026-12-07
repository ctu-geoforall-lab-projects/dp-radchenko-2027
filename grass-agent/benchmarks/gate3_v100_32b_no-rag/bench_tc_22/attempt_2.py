from grass.tools import Tools
tools = Tools()
tools.v_select(ainput="roadsmajor", atype="line", output="bench_named_roads", operator="subset", where="name IS NOT NULL")
