from grass.tools import Tools
tools = Tools()

# Create a copy of the geology vector layer
tools.v_export(input="geology", output="bench_geology_area", format="auto")

# Run v.to.db to populate the area_sqm attribute
tools.v_to_db(map="bench_geology_area", option="area", layer=1, columns="area_sqm")
