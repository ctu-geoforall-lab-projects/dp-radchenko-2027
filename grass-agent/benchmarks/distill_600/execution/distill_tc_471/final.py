from grass.tools import Tools
tools = Tools()

tools.v_patch(
    input=["firestations", "hospitals"],
    output="distill_emergency_pts_merged",
)

tools.v_buffer(
    input="distill_emergency_pts_merged",
    output="distill_emergency_buf250m_raw",
    distance=250,
)

tools.v_dissolve(
    input="distill_emergency_buf250m_raw",
    output="distill_emergency_buf250m_zones",
)
