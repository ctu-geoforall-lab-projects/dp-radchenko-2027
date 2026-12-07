from grass.tools import Tools
tools = Tools()

# Step 1: Create a 75 m buffer around the stream lines while keeping the
# overlapping buffers cut up instead of fused. The -t flag transfers
# categories/attributes so individual buffers remain distinguishable.
tools.v_buffer(
    input="streams",
    output="distill_streams_undissolved_75m",
    type="line",
    distance=75,
    flags="t",
    overwrite=True,
)

# Step 2: Add a constant attribute column so that every buffer area can be
# grouped together for dissolving.
tools.v_db_addcolumn(
    map="distill_streams_undissolved_75m",
    columns="dissolve_val int",
)

tools.v_db_update(
    map="distill_streams_undissolved_75m",
    column="dissolve_val",
    value="1",
)

# Step 3: Dissolve all overlapping buffer polygons sharing the same value
# into a single unified riparian zone map.
tools.v_dissolve(
    input="distill_streams_undissolved_75m",
    output="distill_streams_dissolved_75m",
    column="dissolve_val",
    overwrite=True,
)
