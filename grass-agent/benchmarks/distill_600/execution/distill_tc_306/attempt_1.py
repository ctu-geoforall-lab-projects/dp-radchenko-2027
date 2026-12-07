from grass.tools import Tools

tools = Tools()

# Raw 60 m buffer: keep individual (overlapping) buffers instead of fusing them.
# The -t flag transfers categories/attributes and cuts up buffers where they
# overlap, so overlapping buffers stay as separate features (not dissolved).
tools.v_buffer(
    input="streams",
    output="distill_streams_buf60m_raw",
    type="line",
    distance=60,
    flags="t",
)

# Dissolved 60 m corridor: default v.buffer behavior fuses overlapping buffers
# into a single merged corridor polygon.
tools.v_buffer(
    input="streams",
    output="distill_streams_buf60m_dissolved",
    type="line",
    distance=60,
)
