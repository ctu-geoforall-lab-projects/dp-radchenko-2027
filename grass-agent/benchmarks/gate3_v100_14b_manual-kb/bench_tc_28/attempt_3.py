from grass.tools import Tools
tools = Tools()

# Create a copy of the geology vector map
tools.g_copy(vector="geology", output="bench_geology_metrics")

# Calculate area and perimeter for each polygon and update the attribute table
tools.v_to_db(map="bench_geology_metrics", type="boundary", option="area", columns="area_sqm", units="meters")
tools.v_to_db(map="bench_geology_metrics", type="boundary", option="perimeter", columns="perimeter_m", units="meters")
