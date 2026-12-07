from grass.tools import Tools

tools = Tools()

tools.v_select(
    ainput="census",
    atype="area",
    binput="firestations",
    btype="point",
    operator="intersects",
    output="distill_census_with_firestations",
    overwrite=True,
)

tools.v_extract(
    input="distill_census_with_firestations",
    type="centroid",
    output="distill_census_fire_centroids",
    overwrite=True,
)
