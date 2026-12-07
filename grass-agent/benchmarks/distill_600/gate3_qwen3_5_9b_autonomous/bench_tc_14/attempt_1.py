from grass.tools import Tools
import grass.script

tools = Tools()

# Create a temporary region context to handle potential extent/resolution changes
# and ensure we don't permanently alter the user's computational region
with grass.script.RegionManager():
    # Clean duplicate line segments (break, rmdupl) and snap nodes
    # The order matters: break creates vertices at intersections, rmdupl removes duplicates
    # snap snaps vertices close to each other.
    
    # First pass: Break lines to ensure topology is consistent before snapping and removing duplicates
    bench_roads_break = "bench_roads_break"
    tools.v_clean(
        input="roadsmajor",
        output=bench_roads_break,
        tool="break",
        layer="-1",
        type="line",
        threshold=0  # Threshold is ignored for 'break'
    )
    
    # Second pass: Remove duplicate geometry features created by break or existing duplicates
    bench_roads_rmdupl = "bench_roads_rmdupl"
    tools.v_clean(
        input=bench_roads_break,
        output=bench_roads_rmdupl,
        tool="rmdupl",
        layer="-1",
        type="line,boundary",
        threshold=0  # Threshold is ignored for 'rmdupl'
    )
    
    # Third pass: Snap nodes to vertices within the 1-meter threshold
    bench_roads_snap = "bench_roads_snap"
    tools.v_clean(
        input=bench_roads_rmdupl,
        output=bench_roads_snap,
        tool="snap",
        layer="-1",
        type="line,boundary",
        threshold=1.0  # Snap distance in map units (meters)
    )
    
    # Fourth pass: Remove duplicates again after snapping, as snapping might create coincident vertices/lines
    bench_roads_clean = "bench_roads_clean"
    tools.v_clean(
        input=bench_roads_snap,
        output=bench_roads_clean,
        tool="rmdupl",
        layer="-1",
        type="line,boundary",
        threshold=0  # Threshold is ignored for 'rmdupl'
    )

# If the user specifically wanted a single combined step using -c flag:
# tools.v_clean(
#     input="roadsmajor",
#     output="bench_roads_clean",
#     tool="break,rmdupl,snap,rmdupl", # Order implies break -> rmdupl -> snap -> rmdupl
#     type="line,boundary",
#     threshold=1.0,
#     flags="-c" # Combines recommended follow-up tools automatically
# )
