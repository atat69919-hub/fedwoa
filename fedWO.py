import marimo

__generated_with = "0.23.8"
app = marimo.App(
    width="medium",
    app_title="fedow",
    layout_file="layouts/fedWO.grid.json",
)


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
