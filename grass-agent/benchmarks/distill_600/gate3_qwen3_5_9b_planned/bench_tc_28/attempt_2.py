from grass.tools import Tools

tools = Tools()

output_map = "bench_geology_metrics"
gs.initgrass()

try:
    tools.v_copy(map="geology", copy_map=output_map)
except AttributeError:
    gs.gis_command("v.copy", map="geology", copy_map=output_map)

tools.v_to_db(map=output_map, layer="1", type="centroid", option="area", columns="area_sqm", units="square meters")
tools.v_to_db(map=output_map, layer="1", type="centroid", option="perimeter", columns="perimeter_m")
