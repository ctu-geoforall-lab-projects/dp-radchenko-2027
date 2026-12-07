import io
from grass.tools import Tools

tools = Tools()

rules = io.StringIO("1 thru 200 = 1\n201 thru 400 = 2\n* = NULL\n")

tools.r_reclass(
    input="geology",
    output="distill_geology_two_zones",
    rules=rules,
    title="Geology reclassified into two zones",
    overwrite=True,
)

tools.r_univar(
    map="elevation",
    zones="distill_geology_two_zones",
    output="distill_geology_zone_mean_elev",
    format="csv",
    overwrite=True,
)
