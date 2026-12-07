from grass.tools import Tools

tools = Tools()

# Merge the schools and hospitals point layers into a single vector point map.
# Do NOT use the -e flag: it requires identical table structures (16 cols in
# hospitals vs 29 cols in schools). Plain v.patch combines the geometries and
# keeps the attribute table of layer 1 without enforcing column parity.
tools.v_patch(
    input="schools,hospitals",
    output="distill_schools_hospitals_merged",
    overwrite=True,
)
