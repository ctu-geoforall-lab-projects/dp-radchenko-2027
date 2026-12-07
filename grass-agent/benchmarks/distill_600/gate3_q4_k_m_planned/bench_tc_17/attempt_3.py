from grass.tools import Tools

tools = Tools()

# Smooth the elevation raster with a 5x5 moving average window using Tukey's
# biweight diffusivity function. The -p flag is used to apply a softer version
# of the Tukey function, which preserves finer details better than the default.
tools.r_smooth_edgepreserve(
    input="elevation",
    output="bench_elevation_smoothed",
    threshold=5,
    lambda_=0.1,
    steps=10,
    function="tukey",
    flags="p",
)
