from grass.tools import Tools
tools = Tools()

tools.r_clump(
    input="landuse",
    output="distill_landuse_contiguous_clumps",
    title="Contiguous clumps of identical landuse categories",
)
