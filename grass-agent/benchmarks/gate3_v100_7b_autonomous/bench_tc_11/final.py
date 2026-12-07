from grass.tools import Tools
tools = Tools()

# Inspect the dataset layers and get manual cards for required modules
tools.get_manual_card(module_name='v.in.ogr')
tools.get_manual_card(module_name='v.select')
tools.get_manual_card(module_name='v.buffer')

# Import points.geojson and extract the point with cat=1
tools.v_in_ogr(input='points.geojson', output='extracted_points', options='overwrite')

# Select the point with cat=1
tools.v_select(input='extracted_points', where='cat=1', output='point_cat1', options='overwrite')

# Create concentric 250-meter buffer rings from 250 to 2000 meters
buffer_distances = [250, 500, 750, 1000, 1250, 1500, 1750, 2000]
for distance in buffer_distances:
    output_buffer = f'point_cat1_buffer_{distance}'
    tools.v_buffer(input='point_cat1', output=output_buffer, distance=distance, type='point', units='meters', overwrite=True)

# Combine all buffer outputs into a single vector map
tools.v_merge(input=buffer_distances, output='bench_point_buffers', overwrite=True)
