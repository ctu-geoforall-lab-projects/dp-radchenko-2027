from grass.tools import Tools
tools = Tools()

# Census is a polygon (area/centroid) layer; convert its centroids into
# true point features in a new vector map.
tools.v_to_points(
    input="census",
    layer="1",
    type="centroid",
    output="distill_census_centroids",
)
