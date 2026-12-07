from grass.tools import Tools

tools = Tools()

tools.r_fill_dir(
    input="elevation",
    output="distill_elev_pitfilled",
    direction="distill_elev_pit_dir",
    format="grass",
    overwrite=True,
)
