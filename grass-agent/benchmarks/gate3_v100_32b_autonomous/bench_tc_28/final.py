from grass.tools import Tools
tools = Tools()

# Inspect the geology vector map
geology_info = tools.describe_vector(map_name="geology")

# Since the task is to populate area_sqm and perimeter_m attributes, we need to use v.to.db for this operation.
# First, create a copy of the geology vector map
tools.g_copy_vector(map="geology", output="bench_geology_metrics")

# Now, calculate the area and perimeter of each polygon and upload these values to the attribute table
tools.v_to_db(map="bench_geology_metrics", type="area", option="area", columns="area_sqm", units="sqm")
tools.v_to_db(map="bench_geology_metrics", type="boundary", option="length", columns="perimeter_m", units="m")
