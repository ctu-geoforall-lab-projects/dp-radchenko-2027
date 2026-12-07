from grass.tools import Tools

tools = Tools()

# Extract schools (points) where CORECAPACI > 500
tools.v_extract(
    input="schools",
    type="point",
    where="CORECAPACI > 500",
    output="distill_schools_cap_over_500",
    overwrite=True,
)
