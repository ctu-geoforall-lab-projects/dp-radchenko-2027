from grass.tools import Tools
tools = Tools()

# Step 1: Create a copy of the geology vector map
tools.v_copy(input="geology", output="bench_geology_area")

# Step 2: Calculate the area of each polygon in the copied vector map
tools.v_report(map="bench_geology_area", columns="area_sqm=area", units="meters")
