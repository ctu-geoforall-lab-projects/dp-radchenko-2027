from grass.tools import Tools
tools = Tools()

# Buffer around street lines. By default v.buffer fuses overlapping buffers
# into single continuous areas (dissolved result).
tools.v_buffer(
    input="streets",
    type="line",
    output="distill_streets_buf65m_dissolved",
    distance=65,
    overwrite=True,
)

# Buffer around street lines with the -t flag: categories and attributes are
# transferred, so buffers of individual features remain unmerged and keep
# their original attributes.
tools.v_buffer(
    input="streets",
    type="line",
    output="distill_streets_buf65m_individual",
    distance=65,
    flags="t",
    overwrite=True,
)
