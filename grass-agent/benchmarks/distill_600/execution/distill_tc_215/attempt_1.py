from grass.tools import Tools
tools = Tools()

tools.v_extract(
    input="census",
    type="centroid",
    output="census_centroids_tmp",
)

tools.v_type(
    input="census_centroids_tmp",
    from_type="centroid",
    to_type="point",
    output="distill_census_centroid_pts",
)
