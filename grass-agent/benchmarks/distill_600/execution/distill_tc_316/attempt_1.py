from grass.tools import Tools

tools = Tools()

# Both schools and hospitals are point layers (schools: 167 points,
# hospitals: 160 points). Merge them into one combined point vector map.
# The -e flag shifts category values so that the attribute records of the
# two inputs do not collide in the patched output (layer 1 tables only).
tools.v_patch(
    input="schools,hospitals",
    output="distill_schools_hospitals_merged",
    flags="e",
    overwrite=True,
)
