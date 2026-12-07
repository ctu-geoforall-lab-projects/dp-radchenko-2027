from grass.tools import Tools
tools = Tools()
tools.v_select(ainput="geology", output="bench_named_geology", atype="area", condition="\"GEO_NAME\" != 'null'")
