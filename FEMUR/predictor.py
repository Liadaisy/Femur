def predict_implant_size(mask):

    depth = mask.shape[0]

    if depth < 40:
        return 180, 82
    elif depth < 80:
        return 220, 89
    else:
        return 260, 94