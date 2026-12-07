from grass.tools import Tools

tools = Tools()

# Import the points GeoJSON as a vector map
tools.v_in_ogr(input="points.geojson", output="points")

# Extract the single point with cat=1
tools.v_extract(input="points", output="point_cat1", cats="1")

# Create concentric 250 m buffer rings from 250 m up to 2000 m.
# Supplying multiple distances to v.buffer produces nested ring polygons
# (0-250 disc, then 250-500, ..., 1750-2000 annuli).
tools.v_buffer(
    input="point_cat1",
    output="bench_point_buffers",
    type="point",
    distance="250,500,750,1000,1250,1500,1750,2000",
)
