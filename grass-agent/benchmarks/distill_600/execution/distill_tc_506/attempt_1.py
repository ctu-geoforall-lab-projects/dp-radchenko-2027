from grass.tools import Tools
tools = Tools()

tools.v_patch(
    input=["firestations", "hospitals"],
    output="distill_emergency_service_pts",
    flags="e",
)
