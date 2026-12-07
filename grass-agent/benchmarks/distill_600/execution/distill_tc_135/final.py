from grass.tools import Tools

tools = Tools()

tools.v_hull(
    input="firestations",
    output="distill_firestations_convex_hull",
    flags="f",
    overwrite=True,
)
