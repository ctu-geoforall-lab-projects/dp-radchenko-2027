from grass.tools import Tools
tools = Tools()

rules = io.StringIO(
    "*:100:1\n"
    "100:130:2\n"
    "130:*:3\n"
)

tools.r_recode(
    input="elevation",
    output="distill_elev_three_zones",
    rules=rules,
)

tools.r_clump(
    input="distill_elev_three_zones",
    output="distill_elev_zone_clumps",
)
