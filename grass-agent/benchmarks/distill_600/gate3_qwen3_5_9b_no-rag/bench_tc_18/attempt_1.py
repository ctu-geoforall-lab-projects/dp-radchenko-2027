from grass.tools import Tools
tools = Tools()
dissolved_rast = tools.v_dissolve(map="geology", field="GEO_NAME", output="bench_geology_dissolved")
