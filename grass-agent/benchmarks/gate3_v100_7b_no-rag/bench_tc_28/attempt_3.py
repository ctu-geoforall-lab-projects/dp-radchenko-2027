from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.v_copy(input="geology", output="bench_geology_metrics")

# Add area_sqm attribute
tools.v_addcolumn(map="bench_geology_metrics", columns="area_sqm double precision")

# Calculate area and update area_sqm attribute
tools.v_area(map="bench_geology_metrics", column="area_sqm")

# Add perimeter_m attribute
tools.v_addcolumn(map="bench_geology_metrics", columns="perimeter_m double precision")

# Calculate perimeter and update perimeter_m attribute
tools.v_build(map="bench_geology_metrics", column="perimeter_m")
