from grass.tools import Tools
tools = Tools()

tools.v_patch(
    input=["hospitals", "firestations"],
    output="distill_emergency_combined_pts",
)
