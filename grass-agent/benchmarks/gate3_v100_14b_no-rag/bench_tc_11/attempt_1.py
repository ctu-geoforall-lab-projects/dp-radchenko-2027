from grass.tools import Tools
tools = Tools()

# Import points.geojson
tools.v_import(input="points.geojson", output="points")

# Extract the point with cat=1
tools.v_extract(input="points", output="single_point", where="cat=1")

# Create concentric 250-meter buffer rings from 250 to 2000 meters
tools.v_buffer(input="single_point", output="bench_point_buffers", type="point", distances="250,500,750,1000,1250,1500,1750,2000")
