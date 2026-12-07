from grass.tools import Tools
tools = Tools()
tools.v_extract(input="geology", where="GEO_NAME IS NOT NULL", output="bench_named_geology")
