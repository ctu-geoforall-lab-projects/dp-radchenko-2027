from grass.tools import Tools
tools = Tools()

# Combine hospitals and firestations into a single emergency facilities map
tools.v_patch(
    input=["hospitals", "firestations"],
    output="distill_emergency_facilities",
)

# Create a 500 m dissolved service buffer around all facilities.
# v.buffer fusions (dissolves) the buffer geometries by default,
# so the output is already a single dissolved service area.
tools.v_buffer(
    input="distill_emergency_facilities",
    type="point",
    distance=500,
    output="distill_emergency_service_500m",
)
