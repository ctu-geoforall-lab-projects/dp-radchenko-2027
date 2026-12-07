from grass.tools import Tools
tools = Tools()

# The only lake-related raster available in this dataset is `lakes`.
# Cells with data are treated as lake cells (1), NULL cells as non-lake (0).
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(lakes), 0, 1)")

# Optional but harmless: give the binary mask a simple color table
tools.r_colors(map="bench_lakes_mask", color="grey")
