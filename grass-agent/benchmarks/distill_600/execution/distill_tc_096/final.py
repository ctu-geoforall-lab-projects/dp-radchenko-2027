from grass.tools import Tools
import io

tools = Tools()

rules = io.StringIO("50:90:1\n90:120:2\n120:150:3\n150:200:4\n")
tools.r_recode(
    input="elevation",
    output="distill_elev_four_bands",
    rules=rules,
    title="Elevation four bands",
)

tools.r_stats_zonal(
    base="distill_elev_four_bands",
    cover="elevation_shade",
    method="average",
    output="distill_elev_band_mean_shade",
)
