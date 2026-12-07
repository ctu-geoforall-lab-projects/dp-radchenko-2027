from grass.tools import Tools
import io

tools = Tools()

# Broad landuse categories (NC landuse classes 1-7):
#   1 developed            -> 1 Developed
#   2 agriculture          -> 2 Agriculture
#   3 herbaceous           -> 3 Natural vegetation
#   4 shrubland            -> 3 Natural vegetation
#   5 forest               -> 3 Natural vegetation
#   6 water                -> 4 Water
#   7 sediment             -> 5 Bare / sediment
reclass_rules = io.StringIO("""\
1 = 1 Developed
2 = 2 Agriculture
3 4 5 = 3 Natural vegetation
6 = 4 Water
7 = 5 Bare / sediment
* = NULL
end
""")

tools.r_reclass(
    input="landuse",
    output="bench_landuse_reclass",
    rules=reclass_rules,
    title="Landuse reclassified into broad categories",
    overwrite=True,
)
