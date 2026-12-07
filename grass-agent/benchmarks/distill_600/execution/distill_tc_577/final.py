from grass.tools import Tools
tools = Tools()

# Select census areas that are crossed by or touch stream lines.
# "intersects" covers both crossing and touching geometries.
tools.v_select(
    ainput="census",
    atype="area",
    binput="streams",
    btype="line",
    operator="intersects",
    output="distill_census_intersect_streams",
    overwrite=True,
)
