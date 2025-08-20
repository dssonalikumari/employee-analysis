import pandas as pd
import plotly.express as px

# Load your portfolio data
df = pd.read_csv("portfolio.csv")

# Create Circle Packing-like chart using Plotly Treemap
fig = px.treemap(
    df,
    path=["sector", "asset"],   # hierarchy
    values="investment",
    color="sector",             # color by sector
    color_discrete_sequence=px.colors.qualitative.Set3,
    title="Portfolio Allocation - Circle Packing Style"
)

# Export chart as PNG (512x512)
fig.write_image("chart.png", width=512, height=512)

print("✅ chart.png generated (512x512)")
