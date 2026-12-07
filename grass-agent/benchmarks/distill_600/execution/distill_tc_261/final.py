from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    pcurvature="distill_elev_pcurv",
    tcurvature="distill_elev_tcurv",
)
