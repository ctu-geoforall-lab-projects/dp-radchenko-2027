from grass.tools import Tools
import grass.script
tools = Tools()

# Define input and output map names exactly as available in the dataset
input_vector_map_name = "geology"
clip_vector_map_name = "boundary_region"
output_vector_map_name = "bench_geology_clipped"

# Execute v.clip to clip geology polygons with boundary_region polygon
tools.v_clip(input=input_vector_map_name, clip=clip_vector_map_name, output=output_vector_map_name)
