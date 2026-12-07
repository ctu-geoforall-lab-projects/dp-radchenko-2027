from grass.tools import Tools

tools = Tools()

# 100 m buffers around firestations, fused/dissolved into single multipart areas.
# Default v.buffer behaviour fuses overlapping buffers and does not transfer categories.
tools.v_buffer(
    input="firestations",
    type="point",
    output="distill_fire_buf100m_raw",
    distance=100.0,
    overwrite=True,
)

# Dissolve the fused buffers to guarantee a single multipart area result.
tools.v_dissolve(
    input="distill_fire_buf100m_raw",
    output="distill_fire_buf100m_merged",
    overwrite=True,
)

# 100 m buffers preserving individual circles with original categories (-t flag).
tools.v_buffer(
    input="firestations",
    type="point",
    output="distill_fire_buf100m_separate",
    distance=100.0,
    flags="t",
    overwrite=True,
)
