from grass.tools import Tools
tools = Tools()

# Import boundary.shp
imported = tools.v_import(input="boundary.shp", output="boundary", flags="o")

# Create a 50-meter buffer around the boundary
buffered = tools.v_buffer(input=imported, output="boundary_buffer", distance=50, type="area", flags="t")

# Calculate mean elevation for each buffered polygon using r.statistics
# v.what.rast queries at centroids, but we need mean elevation over the polygon area
tools.r_stats(raster="elevation", vector=buffered, column="elev_mean", output="elev_stats")

# Copy the buffered polygons with statistics to bench_boundary_buffer
final_output = "bench_boundary_buffer"
tools.v_copy(input=buffered, output=final_output)
