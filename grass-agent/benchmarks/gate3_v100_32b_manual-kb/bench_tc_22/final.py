from grass.tools import Tools
tools = Tools()

tools.v_extract(input="roads", output="bench_named_roads", where="name IS NOT NULL")
