import numpy as np

def segment_femur(volume):

    volume = volume.astype(np.float32)

    # If single slice → stack into 32 depth
    if len(volume.shape) == 2:
        volume = np.stack([volume]*32, axis=0)

    if volume.shape[0] < 8:
        volume = np.repeat(volume, 32, axis=0)

    # Normalize
    volume = volume / np.max(volume)

    # Strong threshold
    mask = volume > 0.2

    return mask