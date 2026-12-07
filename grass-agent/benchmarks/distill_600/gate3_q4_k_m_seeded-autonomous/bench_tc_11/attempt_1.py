from grass.tools import Tools

tools = Tools()

# Import points.geojson into a new vector map 'bench_points'
tools.v_import(input="points.geojson", output="bench_points")

# Extract only the point with cat=1 (cats is a comma-separated string)
tools.v_extract(
    input="bench_points",
    cats="1",
    output="bench_point_250m",
)

# Create a 250 m buffer around the extracted point
tools.v_buffer(
    input="bench_point_250m",
    distance=250,
    output="bench_point_250m_buffer",
)

# Extract only the point with cat=1 again (reuse the same map)
tools.v_extract(
    input="bench_points",
    cats="1",
    output="bench_point_500m",
)

# Create a 500 m buffer around the extracted point
tools.v_buffer(
    input="bench_point_500m",
    distance=500,
    output="bench_point_500m_buffer",
)

# Extract only the point with cat=1 again (reuse the same map)
tools.v_extract(
    input="bench_points",
    cats="1",
    output="bench_point_750m",
)

# Create a 750 m buffer around the extracted point
tools.v_buffer(
    input="bench_point_750m",
    distance=750,
    output="bench_point_750m_buffer",
)

# Extract only the point with cat=1 again (reuse the same map)
tools.v_extract(
    input="bench_points",
    cats="1",
    output="bench_point_1000m",
)

# Create a 1000 m buffer around the extracted point
tools.v_buffer(
    input="bench_point_1000m",
    distance=1000,
    output="bench_point_1000m_buffer",
)

# Extract only the point with cat=1 again (reuse the same map)
tools.v_extract(
    input="bench_points",
    cats="1",
    output="bench_point_1250m",
)

# Create a 1250 m buffer around the extracted point
tools.v_buffer(
    input="bench_point_1250m",
    distance=1250,
    output="bench_point_1250m_buffer",
)

# Extract only the point with cat=1 again (reuse the same map)
tools.v_extract(
    input="bench_points",
    cats="1",
    output="bench_point_1500m",
)

# Create a 1500 m buffer around the extracted point
tools.v_buffer(
    input="bench_point_1500m",
    distance=1500,
    output="bench_point_1500m_buffer",
)

# Extract only the point with cat=1 again (reuse the same map)
tools.v_extract(
    input="bench_points",
    cats="1",
    output="bench_point_1750m",
)

# Create a 1750 m buffer around the extracted point
tools.v_buffer(
    input="bench_point_1750m",
    distance=1750,
    output="bench_point_1750m_buffer",
)

# Extract only the point with cat=1 again (reuse the same map)
tools.v_extract(
    input="bench_points",
    cats="1",
    output="bench_point_2000m",
)

# Create a 2000 m buffer around the extracted point
tools.v_buffer(
    input="bench_point_2000m",
    distance=2000,
    output="bench_point_2000m_buffer",
)

# Merge all the buffered areas into a single map
tools.v_patch(
    input=[
        "bench_point_250m_buffer",
        "bench_point_500m_buffer",
        "bench_point_750m_buffer",
        "bench_point_1000m_buffer",
        "bench_point_1250m_buffer",
        "bench_point_1500m_buffer",
        "bench_point_1750m_buffer",
        "bench_point_2000m_buffer",
    ],
    output="bench_point_buffers",
)
