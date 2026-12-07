from grass.tools import Tools

tools = Tools()

# Create temporary copies without attribute tables to avoid schema mismatch
tools.v_extract(
    input="schools",
    output="tmp_schools_geom",
    flags="t",
    overwrite=True,
)
tools.v_extract(
    input="hospitals",
    output="tmp_hospitals_geom",
    flags="t",
    overwrite=True,
)

# Merge the geometry-only point layers into the requested output map
tools.v_patch(
    input="tmp_schools_geom,tmp_hospitals_geom",
    output="distill_schools_hospitals_merged",
    flags="e",
    overwrite=True,
)
