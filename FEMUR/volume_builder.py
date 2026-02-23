import numpy as np

def build_volume(slices):
    volume = np.stack(slices, axis=0)

    # Ensure at least 3D depth
    if volume.shape[0] < 8:
        volume = np.repeat(volume, 32, axis=0)

    return volume