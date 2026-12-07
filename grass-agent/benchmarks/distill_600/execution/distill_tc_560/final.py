from grass.tools import Tools

tools = Tools()

tools.v_buffer(
    input="firestations",
    type="point",
    distance=90,
    output="distill_firestations_ind_buf90m",
    flags="t",
)
