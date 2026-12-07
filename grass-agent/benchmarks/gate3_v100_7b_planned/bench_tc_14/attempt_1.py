from grass.tools import Tools
tools = Tools()

# Break lines and remove duplicates
tools.v_clean(input="roadsmajor", tool=["break", "rmdupl"], threshold=0, output="roadsmajor_clean", type="line")

# Snap nodes with a 1-meter threshold
tools.v_clean(input="roadsmajor_clean", tool="snap", threshold=1, output="roadsmajor_clean_snapped", type="line")

# Rename the final output
tools.v_clean(input="roadsmajor_clean_snapped", output="bench_roads_clean", type="line")
