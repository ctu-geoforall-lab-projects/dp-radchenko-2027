from grass.tools import Tools
tools = Tools()

tools.v_to_points(
    input="zipcodes",
    type="centroid",
    output="distill_zipcodes_centroid_points",
)
