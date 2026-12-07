from grass.tools import Tools
tools = Tools()
import grass.script

# Import points.geojson
tools.v_import(input="points.geojson", output="imported_points", flags="o")

# Extract the point with cat=1
tools.v_extract(input="imported_points", cats="1", output="selected_point")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffer_distance = 250
buffer_increment = 250
max_buffer = 2000

buffers = []
while buffer_distance <= max_buffer:
    buffer_output = f"buffer_{buffer_distance}"
    tools.v_buffer(input="selected_point", distance=buffer_distance, output=buffer_output, flags="t")
    buffers.append(buffer_output)
    buffer_distance += buffer_increment

# Dissolve overlapping buffers to create rings
final_buffers = []
for i in range(len(buffers)):
    if i == 0:
        # The innermost buffer is the first ring
        ring_output = f"ring_{buffer_increment}"
        tools.v_extract(input=buffers[i], output=ring_output)
        final_buffers.append(ring_output)
    else:
        # Subtract the previous buffer from the current one to create a ring
        ring_output = f"ring_{buffer_increment * (i + 1)}"
        tools.v_overlay(ainput=buffers[i], binput=buffers[i-1], operator="not", output=ring_output, flags="t")
        final_buffers.append(ring_output)

# Combine all rings into a single vector map
tools.v_patch(input=','.join(final_buffers), output="bench_point_buffers")
