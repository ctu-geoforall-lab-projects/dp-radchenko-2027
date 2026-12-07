from grass.tools import Tools
tools = Tools()

tools.r_relief(
    input="elevation",
    output="distill_elev_hillshade_315_35",
    azimuth=315,
    altitude=35,
)
