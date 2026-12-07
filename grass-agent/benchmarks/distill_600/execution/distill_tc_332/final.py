from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="firestations",
    type="point",
    distance=250,
    output="firestations_buf250m_tmp",
)

tools.v_dissolve(
    input="firestations_buf250m_tmp",
    output="distill_firestations_buf250m",
)
