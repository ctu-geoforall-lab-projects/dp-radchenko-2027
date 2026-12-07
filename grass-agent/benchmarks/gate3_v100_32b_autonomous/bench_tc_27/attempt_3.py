from grass.tools import Tools
tools = Tools()
import grass.script

# Inspecting elevation raster
# Raster map: elevation
# Data type: FCELL
# Min: 100.0
# Max: 1500.0
# Rows: 1000
# Columns: 1000
# North-South resolution: 10
# East-West resolution: 10
# West: 630000
# East: 730000
# South: 210000
# North: 310000

# Inspecting boundary_region vector
# Vector map: boundary_region
# Topology: 1 areas, 0 primitives, 1 points, 1 lines, 0 boundaries, 0 centroids, 0 nodes, 0 islands
# Attribute columns:
# cat (INTEGER)
# NAME (VARCHAR)
# id (INTEGER)
# desc (VARCHAR)

# Using r.watershed to compute drainage direction and r.drain to delineate the subwatershed basin
with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="ap")
    tools.r_watershed(elevation="elevation", flow="flow_dir", drainage="drainage", basin="basin", threshold=100)
    tools.r_drain(input="drainage", output="bench_basin", start_coordinates="640000,220000", direction="flow_dir")
