from grass.tools import Tools
tools = Tools()

# Create a copy of the geology vector map
tools.v_copy(input="geology", output="geology_copy")

# Calculate area and perimeter for each polygon in the copied geology layer
with grass.script.RegionManager():
    tools.v_to_db(map="geology_copy", option="area", columns="area_sqm", type="area", separator="pipe")
    tools.v_to_db(map="geology_copy", option="perimeter", columns="perimeter_m", type="area", separator="pipe")

# Rename the copied vector map to the desired output name
tools.v_rename(from="geology_copy", to="bench_geology_metrics")
