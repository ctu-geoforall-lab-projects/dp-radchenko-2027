from grass.tools import Tools
tools = Tools()

tools.v_distance(from_="elev_points", to="boundary_region", maxdist="99999999", column="to_id")
tools.db_select(table="v_distance_output", columns="to_id, cat", where="to_id != -1", output="outlet_cat")
outlet_cat = tools.db_select(table="v_distance_output", columns="to_id, cat", where="to_id != -1", output="outlet_cat").stdout.strip()

with grass.script.RegionManager():
    tools.g_region(east="640000", north="220000", west="640000", south="220000", res="100")

tools.v_fillunidirectional(from_="boundary_region", threshold="1", column="flow_dir", output="flow_dir")
tools.v_drain(input="flow_dir", outlet=outlet_cat, output="drainage_path")
tools.r_stream_basins(input="drainage_path", elevation="elevation", output="bench_basin")
