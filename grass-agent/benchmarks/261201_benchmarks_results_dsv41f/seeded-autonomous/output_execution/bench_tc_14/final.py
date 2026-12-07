from grass.tools import Tools
tools = Tools()

# The "road network" layer is taken to be streets@PERMANENT (full street network);
# roadsmajor@PERMANENT would be the major-roads-only alternative.
tools.v_clean(
    input="streets",
    output="bench_roads_clean",
    tool=["snap", "rmdupl"],
    threshold=[1, 0],
    type="line,boundary",
)
