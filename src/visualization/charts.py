"""Chart helpers for outputs and notebooks."""

from __future__ import annotations


def area_chart(df, x: str, y: str, category: str | None = None):
    """Create a simple area/bar chart with matplotlib."""
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 4.5))
    if category and category in df:
        for name, group in df.groupby(category):
            ax.plot(group[x], group[y], marker="o", label=name)
        ax.legend()
    else:
        ax.bar(df[x], df[y])
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    fig.tight_layout()
    return fig


def transition_matrix_heatmap(matrix_df):
    """Create a heatmap for a transition matrix."""
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(8, 6))
    values = matrix_df.drop(columns=["from_class"], errors="ignore")
    image = ax.imshow(values, cmap="YlGnBu")
    fig.colorbar(image, ax=ax, label="Pixel count")
    ax.set_title("LULC transition matrix")
    fig.tight_layout()
    return fig


def carbon_stock_chart(df):
    """Create a carbon stock chart."""
    return area_chart(df, "class_id", "carbon_mg_c")


def carbon_loss_chart(df):
    """Create a carbon loss chart."""
    x = "transition_code" if "transition_code" in df else df.columns[0]
    y = "carbon_loss_mg_c" if "carbon_loss_mg_c" in df else df.columns[-1]
    return area_chart(df, x, y)
