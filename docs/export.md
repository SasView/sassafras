# Saving and exporting

| I want to… | Use |
|---|---|
| Come back to this model later | **Parameters → Save** and **Load** |
| Paste into a logbook, OneNote or Word | **Copy to clipboard → All** |
| Get only the figure | **Copy to clipboard → Figure** (clipboard) or **PNG ↓** (file) |
| Paste a parameter table | **Copy to clipboard → Params** |
| Plot the curve elsewhere | **Copy to clipboard → Data** (pastes into Excel) or **Curve → CSV ↓** |
| Continue the analysis in Python | **Parameters → IQuana notebook ↗** |

## Parameter files

**Save** writes a JSON file with the model, values, polydispersity, slider ranges, χ² window, fit setup,
plot type and package versions. It names the dataset but does **not** contain the data, so keep the
data file as well.

!!! tip
    Save a parameter file for anything you may want again. The browser
    [remembers the last state](reference.md#keeping-settings-between-sessions), but only that one.

## CSV

The file holds Q, I, dI, model, residuals and an `in_window` flag (1 inside the χ² window, 0 outside)
for the active dataset — or Q and model only in **Model only** mode — with the model and parameters in
comment lines at the top. Even in [Multi](multi.md), **CSV ↓** and **Copy to clipboard → Data** export
the active dataset only. The first line says whether the values come from a fit.

## IQuana notebook

This writes a Jupyter notebook that rebuilds what is on screen with
[IQuana](https://sasview.github.io/IQuana/), then opens it in JupyterLab. If **Fit** is on, the
notebook contains the same fit setup. Run the cells down to the check cell first: it prints IQuana's
χ²/N next to the sassafras value.

Good to know:

* Notebooks are saved in `~/sassafras_notebooks`, or the folder given with `--notebook-dir`.
* Data that you dropped on the page, or that were changed on loading, are saved beside the notebook as
  CSV. Otherwise the notebook reads your original file, so do not move it.
* Any differences from sassafras are listed at the top of the notebook. In particular, DREAM falls back
  to the Nelder–Mead simplex (`amoeba`) for mixtures and Multi fits.
* Models with a variable number of shells, such as `core_multi_shell`, cannot be exported yet.
* JupyterLab keeps running after you stop sassafras. Close it with *File → Shut Down*.
