from grass.tools import Tools
tools = Tools()

# Create a copy of the geology vector layer
tools.v_copy(input="geology", output="bench_geology_area")

# Get manual card for v.to.db
manual_card = tools.get_manual_card("v.to.db")
print(manual_card)

# Run v.to.db to populate the area_sqm attribute
tools.v_to_db(map="bench_geology_area", option="area", layer=1, columns="area_sqm")
