import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

df = pd.read_csv(
	"raw_comercial.csv",
	encoding="utf-16",
	engine="python",
	on_bad_lines="skip",
)

fig = px.line(df, y=["Voie0", "Voie1"], title="Voie0 and Voie1")
fig.update_layout(width=1000, height=600)
fig.show(renderer="browser")
