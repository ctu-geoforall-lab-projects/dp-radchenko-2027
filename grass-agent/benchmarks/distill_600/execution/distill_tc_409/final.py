from grass.tools import Tools

tools = Tools()

# Convert the geology polygon boundaries into vector lines.
# Boundaries in the geology map carry no category values, so the resulting
# line map has no categories attached (hence the "_no_cats" name).
tools.v_to_lines(
    input="geology",
    output="distill_geology_bndry_no_cats",
)

# Assign unique category numbers to each line in layer 1.
# v.category option=add requires an output map to be specified.
tools.v_category(
    input="distill_geology_bndry_no_cats",
    output="distill_geology_bndry_lines",
    option="add",
    type="line",
    cat=1,
    step=1,
)
