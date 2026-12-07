from grass.tools import Tools

tools = Tools()

tools.r_clump(
    input="landuse",
    output="distill_landuse_diag_clumps",
    flags="d",
    overwrite=True,
)
