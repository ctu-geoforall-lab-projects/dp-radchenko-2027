from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="geology", dest_vector="bench_geology_metrics")
tools.v_to_db(map="bench_geology_metrics", option="area", columns="area_sqm", type="centroid", units="meters")
tools.v_to_db(map="bench_geology_metrics", option="perimeter", columns="perimeter_m", type="centroid", units="meters")
