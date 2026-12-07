from grass.tools import Tools
tools = Tools()
tools.v_extract(input="streets", type="line", where="name IS NOT NULL", output="bench_named_roads", flags="t")
