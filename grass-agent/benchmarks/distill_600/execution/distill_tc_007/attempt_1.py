from grass.tools import Tools
tools = Tools()

tools.r_relief(
    input="elevation",
    output="distill_elev_relief_315",
    azimuth=315,
    altitude=45,
)
