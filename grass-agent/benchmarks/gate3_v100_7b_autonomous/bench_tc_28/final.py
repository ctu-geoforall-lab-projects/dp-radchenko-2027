from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.v_copy(input="geology", output="bench_geology_metrics")

# Set the computational region to the extent of the geology polygons
with grass.script.RegionManager():
    tools.g_region(vector="bench_geology_metrics", align="geology", flags="p")

# Populate the area_sqm attribute with the area of each polygon
tools.v_to_db(map="bench_geology_metrics", option="area", columns="area_sqm", units="square_meters")

# Populate the perimeter_m attribute with the perimeter of each polygon
tools.v_to_db(map="bench_geology_metrics", option="perimeter", columns="perimeter_m", units="meters")
