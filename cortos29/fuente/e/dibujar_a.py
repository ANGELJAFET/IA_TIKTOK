def pon(S,w,h,sm):
    r=S.render; r.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=sm; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.transmission_bounces=2
    r.resolution_x,r.resolution_y=w,h; r.resolution_percentage=100; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Punchy'; r.image_settings.file_format='PNG'
    if S.world: S.world.cycles.sampling_method='MANUAL'; S.world.cycles.sample_map_resolution=256
