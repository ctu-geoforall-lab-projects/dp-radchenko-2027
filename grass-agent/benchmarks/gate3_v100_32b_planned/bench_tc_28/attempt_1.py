from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.g_copy_vector(input="geology", output="bench_geology_metrics")

# Add area_sqm attribute and populate with polygon areas in square meters
tools.v_to_db(map="bench_geology_metrics", type="area", option="area", columns="area_sqm", units="meters", overwrite=True)

# Add perimeter_m attribute and populate with polygon perimeters in meters
tools.v_to_db(map="bench_geology_metrics", type="area", option="perimeter", columns="perimeter_m", units="meters", overwrite=True)
