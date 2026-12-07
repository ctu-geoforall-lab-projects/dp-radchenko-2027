from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    pcurvature="distill_elev_prof_curv",
    format="degrees",
    precision="FCELL",
    overwrite=True,
)
