from grass.tools import Tools
tools = Tools()

# Combine hospitals and firestations into a single emergency facilities map
tools.v_patch(
    input=["hospitals", "firestations"],
    output="distill_emergency_facilities",
)

# Create a 500 m buffer around all facilities
tools.v_buffer(
    input="distill_emergency_facilities",
    type="point",
    distance=500,
    output="distill_emergency_service_500m_buf",
)

# Add a constant column so all buffers get dissolved together
tools.v_db_addcolumn(
    map="distill_emergency_service_500m_buf",
    columns="dissolve_id integer",
)

tools.v_db_update(
    map="distill_emergency_service_500m_buf",
    column="dissolve_id",
    value="1",
)

# Dissolve the buffer into a single service area
tools.v_dissolve(
    input="distill_emergency_service_500m_buf",
    column="dissolve_id",
    output="distill_emergency_service_500m",
)
