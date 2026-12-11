from __future__ import annotations

from typing import TYPE_CHECKING

import plotly.graph_objects as go

from ridgeplot_examples._lincoln_weather import main as lincoln_weather

if TYPE_CHECKING:
    pass


def main() -> go.Figure:
    fig = lincoln_weather()

    # Ridgeline traces are plain filled areas, so Plotly doesn't draw a color
    # bar for them. We add an invisible marker trace whose only job is to
    # render one. It is anchored at an existing data point so that it does not
    # change the axis ranges.
    anchor = fig.data[0]
    fig.add_trace(
        go.Scatter(
            x=[float(anchor.x[0])],
            y=[float(anchor.y[0])],
            mode="markers",
            marker=dict(
                size=0,
                opacity=0,
                colorscale="Inferno",
                cmin=-40,
                cmax=110,
                showscale=True,
                colorbar=dict(title="Temperature [F]"),
            ),
            showlegend=False,
            hoverinfo="skip",
        )
    )
    return fig


if __name__ == "__main__":
    fig = main()
    fig.show()