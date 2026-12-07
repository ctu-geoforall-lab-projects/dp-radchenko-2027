from grass.tools import Tools
tools = Tools()
tools.v_dissolve(input="geology", column="GEO_NAME", output="bench_geology_dissolved", aggregate_backend="sql")
