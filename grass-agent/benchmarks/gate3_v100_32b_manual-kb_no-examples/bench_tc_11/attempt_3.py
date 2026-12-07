from grass.tools import Tools
tools = Tools()

# Import points.geojson
tools.v_import(input="points.geojson", output="imported_points", flags="o")

# Extract the point with cat=1
tools.v_extract(input="imported_points", cats="1", output="point_cat1")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffers = []
for distance in range(250, 2001, 250):
    buffer_name = f"buffer_{distance}"
    tools.v_buffer(input="point_cat1", distance=distance, output=buffer_name, flags="t")
    buffers.append(buffer_name)

# Dissolve buffers into a single vector map
tools.v_overlay(a=buffers[0], b=buffers[1], operator="or", output="buffer_combined_1_2", flags="t")
tools.v_overlay(a="buffer_combined_1_2", b=buffers[2], operator="or", output="buffer_combined_1_3", flags="t")
tools.v_overlay(a="buffer_combined_1_3", b=buffers[3], operator="or", output="buffer_combined_1_4", flags="t")
tools.v_overlay(a="buffer_combined_1_4", b=buffers[4], operator="or", output="buffer_combined_1_5", flags="t")
tools.v_overlay(a="buffer_combined_1_5", b=buffers[5], operator="or", output="buffer_combined_1_6", flags="t")
tools.v_overlay(a="buffer_combined_1_6", b=buffers[6], operator="or", output="buffer_combined_1_7", flags="t")
tools.v_overlay(a="buffer_combined_1_7", b=buffers[7], operator="or", output="bench_point_buffers", flags="t")
