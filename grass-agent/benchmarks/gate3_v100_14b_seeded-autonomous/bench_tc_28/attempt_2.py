from grass.tools import Tools
tools = Tools()

# Create a copy of the geology vector map
tools.g_copy(vector="geology", vector_="bench_geology_metrics")

# Populate area_sqm and perimeter_m attributes
tools.v_to_db(map="bench_geology_metrics", type="area", option="area", columns="area_sqm", units="meters")
tools.v_to_db(map="bench_geology_metrics", type="area", option="perimeter", columns="perimeter_m", units="meters")
