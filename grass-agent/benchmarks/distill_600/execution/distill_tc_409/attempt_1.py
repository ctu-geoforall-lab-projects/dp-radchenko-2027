from grass.tools import Tools
tools = Tools()

# Remove categories from the boundaries of the geology polygons
tools.v_category(
    input="geology",
    output="distill_geology_bndry_no_cats",
    option="del",
    cat=-1,
    type="boundary",
)

# Convert boundaries to lines
tools.v_to_lines(
    input="distill_geology_bndry_no_cats",
    output="distill_geology_bndry_lines",
)

# Assign unique category numbers to each line in layer 1
tools.v_category(
    input="distill_geology_bndry_lines",
    option="add",
    cat=1,
    step=1,
    type="line",
)
