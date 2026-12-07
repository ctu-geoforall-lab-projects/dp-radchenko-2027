from grass.tools import Tools
tools = Tools()

# Buffer around street lines: default v.buffer behaviour fuses overlapping
# buffers into single continuous areas (dissolved result).
tools.v_buffer(
    input="streets",
    type="line",
    output="distill_streets_buf65m_dissolved",
    distance=65,
)

# Buffer around street lines with -t flag: categories and attributes are
# transferred, so individual feature buffers remain unmerged and keep their
# original attributes.
tools.v_buffer(
    input="streets",
    type="line",
    output="distill_streets_buf65m_individual",
    distance=65,
    flags="t",
)
