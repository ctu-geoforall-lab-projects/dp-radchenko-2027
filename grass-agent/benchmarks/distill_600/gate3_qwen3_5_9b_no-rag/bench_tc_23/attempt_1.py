from grass.tools import Tools
tools = Tools()
tools.g_is_master()
tools.v_to_rast(input="boundary_state", column="STATEFP")
tools.r_mapcalc(expression="flow_dir = d8(1 + (elev - r_max(elev)) / (r_min(elev) - r_max(elev)))", input="elevation", output="bench_flow_direction")
