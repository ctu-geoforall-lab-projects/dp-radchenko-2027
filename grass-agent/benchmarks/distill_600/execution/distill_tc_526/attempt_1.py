from grass.tools import Tools

tools = Tools()

# Merged (dissolved) 100 m buffers around firestations.
# Default v.buffer behavior fuses overlapping buffers into a single
# (multi)part area and does not transfer categories/attributes.
tools.v_buffer(
    input="firestations",
    type="point",
    output="distill_fire_buf100m_merged",
    distance=100.0,
)

# Separate 100 m buffers with original categories preserved (-t flag),
# so overlapping buffer circles remain individual features.
tools.v_buffer(
    input="firestations",
    type="point",
    output="distill_fire_buf100m_separate",
    distance=100.0,
    flags="t",
)

# Ensure the merged result is truly dissolved into multipart areas.
tools.v_dissolve(
    input="distill_fire_buf100m_merged",
    output="distill_fire_buf100m_merged",
)
