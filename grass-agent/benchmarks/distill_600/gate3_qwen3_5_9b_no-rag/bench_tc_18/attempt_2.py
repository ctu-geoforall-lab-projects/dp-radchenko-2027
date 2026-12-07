from grass.tools import Tools
tools = Tools()
dissolved_rast = tools.v_dissolve(input="geology", column="GEO_NAME", output="bench_geology_dissolved")
