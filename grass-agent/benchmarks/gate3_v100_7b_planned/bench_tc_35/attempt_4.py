from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.v_clean(
        input="elev_points",
        output="cleaned_elev_points",
        tool="break, rmdupl, chdangle, rmbridge, chbridge, rmarea, rmline, rmsa",
        threshold="0,0,0,0,0,0,0,0",
        flags="b",
    )

tools.v_surf_rst(
    input="cleaned_elev_points",
    elevation="bench_interpolated_elevation",
    tension=40.,
    smooth=0.1
)
