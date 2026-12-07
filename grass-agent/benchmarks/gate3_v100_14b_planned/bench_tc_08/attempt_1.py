from grass.tools import Tools
tools = Tools()

tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    observer_elevation=1.75,
    max_distance=-1,
    refraction_coeff=0.14286,
    memory=500,
    flags="be"
)
