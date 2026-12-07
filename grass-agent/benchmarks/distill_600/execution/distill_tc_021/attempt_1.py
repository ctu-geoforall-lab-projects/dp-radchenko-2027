from grass.tools import Tools
tools = Tools()

import grass.script as gs

tools.v_buffer(
    input="firestations",
    output="distill_fire_buf_500m",
    type="point",
    distance=500,
    flags="t",
    overwrite=True,
)

try:
    existing = gs.vector_columns(map="distill_fire_buf_500m", layer=1)
except Exception:
    existing = {}

if "compact_idx" not in existing:
    tools.v_db_addcolumn(
        map="distill_fire_buf_500m",
        columns="compact_idx double precision",
    )

tools.v_to_db(
    map="distill_fire_buf_500m",
    option="compact",
    columns="compact_idx",
    overwrite=True,
)
