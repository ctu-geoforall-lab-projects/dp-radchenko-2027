from grass.tools import Tools
tools = Tools()

# Copy the geology polygons to the output map
tools.v_copy(**{"from": "geology", "to": "bench_geology_area"})

# Calculate polygon area in square meters and store in area_sqm column
tools.v_to_db(map="bench_geology_area", columns="area_sqm", option="area", units="s")
