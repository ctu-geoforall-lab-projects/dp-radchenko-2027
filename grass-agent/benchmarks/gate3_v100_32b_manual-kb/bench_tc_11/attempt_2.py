from grass.tools import Tools
tools = Tools()
import grass.script

# Import points.geojson
tools.v_import(input="points.geojson", output="imported_points", flags="o")

# Extract the point with cat=1
tools.v_extract(input="imported_points", cats="1", output="selected_point")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffer_step = 250
max_buffer = 2000

buffer_rings = []
for distance in range(buffer_step, max_buffer + buffer_step, buffer_step):
    buffer_name = f"buffer_{distance}"
    if buffer_rings:
        tools.v_buffer(input="selected_point", output=buffer_name, distance=distance, minordistance=distance, flags="t")
        tools.v_difference(input=buffer_name, ainput=buffer_name, binput=buffer_rings[-1], output=buffer_name, flags="r")
    else:
        tools.v_buffer(input="selected_point", output=buffer_name, distance=distance, flags="t")
    buffer_rings.append(buffer_name)

# Dissolve all buffer rings into a single map
tools.v_edit(map=buffer_rings[0], tool="merge", type="area", layer=1, flags="s")
tools.v_edit(map=buffer_rings[0], tool="merge", type="boundary", layer=1, flags="s")
tools.v_edit(map=buffer_rings[0], tool="merge", type="centroid", layer=1, flags="s")
tools.v_edit(map=buffer_rings[0], tool="merge", type="point", layer=1, flags="s")

# Rename the final merged map to bench_point_buffers
tools.g_rename(vector=buffer_rings[0], output="bench_point_buffers")

# Clean up intermediate buffer layers
for buffer_name in buffer_rings[1:]:
    grass.script.run_command("g.remove", type="vector", name=buffer_name, flags="f")
