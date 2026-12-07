from grass.tools import Tools

tools = Tools()

# census is a polygon (area) vector map; its area centroids are point features.
# Extract only the centroid features (i.e. the point locations of the area
# centroids) into a new point vector map, keeping the attribute table.
tools.v_extract(
    input="census",
    type="centroid",
    layer="1",
    output="distill_census_area_centroids",
)
