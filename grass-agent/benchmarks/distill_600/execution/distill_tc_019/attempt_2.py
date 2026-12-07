from grass.tools import Tools
tools = Tools()

source = "railroads"
target = "distill_railroads_with_len"

# Copy (overwrite if the target already exists from a previous run)
tools.g_copy(vector=f"{source},{target}", overwrite=True)

# Add the seg_len_m column only if it doesn't already exist;
# if it exists, keep it and overwrite its values below instead.
try:
    tools.v_db_addcolumn(map=target, columns="seg_len_m double precision")
except Exception:
    pass

# Populate (overwrite) seg_len_m with the length of each line in meters
tools.v_to_db(
    map=target,
    type="line",
    option="length",
    columns="seg_len_m",
    units="meters",
)
