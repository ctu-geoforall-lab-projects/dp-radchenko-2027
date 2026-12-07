from grass.tools import Tools
tools = Tools()

# Convert hospitals vector to raster
tools.v_to_rast(
    input="hospitals",
    output="bench_hospitals_raster",
    type="point",
    use="cat"
)

# Calculate minimum Euclidean distance from each cell to the nearest hospital
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="bench_hospitals_raster")
    tools.r_distance(
        input="bench_hospitals_raster",
        output="bench_distance",
        metric="euclidean",
        method="minimum"
    )
