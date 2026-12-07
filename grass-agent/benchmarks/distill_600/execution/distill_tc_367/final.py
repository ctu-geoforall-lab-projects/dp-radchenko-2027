from grass.tools import Tools
tools = Tools()

tools.r_neighbors(
    input="elevation",
    output="distill_elev_mean5x5",
    size=5,
    method="average",
)

tools.r_mapcalc(
    expression="distill_elev_tpi_5x5 = elevation - distill_elev_mean5x5"
)
