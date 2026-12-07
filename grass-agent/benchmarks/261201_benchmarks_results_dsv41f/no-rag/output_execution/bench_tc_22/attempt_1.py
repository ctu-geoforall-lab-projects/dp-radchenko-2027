from grass.tools import Tools
tools = Tools()

tools.v_extract(input="streets", output="bench_named_roads", type="line", where="NAME IS NOT NULL AND NAME != ''")
