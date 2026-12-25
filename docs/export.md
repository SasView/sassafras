# Saving and exporting

| I want to… | Use |
|---|---|
| Come back to this model later | **Parameters → Save** and **Load** |
| Paste into a logbook, OneNote or Word | **Copy to clipboard → All** |
| Get only the figure | **Figure** (clipboard) or **PNG ↓** (file) |
| Paste a parameter table | **Params** |
| Plot the curve elsewhere | **Data** (pastes into Excel) or **CSV ↓** |
| Continue the analysis in Python | **IQuana notebook ↗** |

## Parameter files

**Save** writes a JSON file with the model, values, polydispersity, slider ranges, χ² window, fit setup,
plot type and package versions. It names the dataset but does **not** contain the data, so keep the
data file as well.

!!! tip
    Save a parameter file for anything you may want again. The page remembers its last state only for
    the same address, and the address changes at each start unless you
    [fix the port](reference.md#keeping-settings-between-sessions).

## CSV

The file holds Q, I, dI, model and residuals for the active dataset, with the model and parameters in
comment lines at the top.

## IQuana notebook

This writes a Jupyter notebook that rebuilds what is on screen with
[IQuana](https://sasview.github.io/IQuana/), then opens it in JupyterLab. If **Fit** is on, the
notebook contains the same fit setup. Run the check cell first: it prints IQuana's χ²/N next to the
sassafras value.

Good to know:

* Notebooks are saved in `~/sassafras_notebooks`, or the folder given with `--notebook-dir`.
* Data that you dropped on the page, or that were changed on loading, are saved beside the notebook as
  CSV. Otherwise the notebook reads your original file, so do not move it.
* Any differences from sassafras are listed at the top of the notebook.
* Models with a variable number of shells, such as `core_multi_shell`, cannot be exported yet.
* JupyterLab keeps running after you stop sassafras. Close it with *File → Shut Down*.
