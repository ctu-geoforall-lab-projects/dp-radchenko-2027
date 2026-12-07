from grass.tools import Tools

tools = Tools()

tools.r_relief(
    input="elevation",
    output="distill_hillshade_az315_alt40",
    altitude=40,
    azimuth=315,
)
