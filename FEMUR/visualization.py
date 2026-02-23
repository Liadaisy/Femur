import numpy as np
import plotly.graph_objects as go

def visualize_3d(mask):

    mask = mask.astype(np.uint8)

    coords = np.argwhere(mask > 0)

    if coords.shape[0] == 0:
        return go.Figure()

    # 🔥 Downsample to max 20k points
    if coords.shape[0] > 20000:
        indices = np.random.choice(coords.shape[0], 20000, replace=False)
        coords = coords[indices]

    z = coords[:, 0]
    y = coords[:, 1]
    x = coords[:, 2]

    fig = go.Figure(data=[
        go.Scatter3d(
            x=x,
            y=y,
            z=z,
            mode='markers',
            marker=dict(
                size=2,
                color=z,
                colorscale='Viridis',
                opacity=0.8
            )
        )
    ])

    fig.update_layout(
        scene=dict(
            xaxis_visible=False,
            yaxis_visible=False,
            zaxis_visible=False
        ),
        margin=dict(l=0, r=0, b=0, t=0)
    )

    return fig