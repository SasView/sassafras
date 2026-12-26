# Troubleshooting

Messages appear in the line above the plot. If the page stops responding, look in the terminal where
you started sassafras.

## Starting

**"Could not compile …"**
:   sasmodels found no working C compiler. See [Installation](installation.md#c-compiler).

**No browser tab opens**
:   Copy the `http://127.0.0.1:…` address from the terminal into a browser.

**"Lost contact with the sassafras server" or "Invalid local GUI token"**
:   Sassafras was stopped or restarted. Start it if needed, then reload the page at the address in the
    terminal.

**My last model is not restored**
:   The session used another port, usually because a second sassafras was running. See
    [Keeping settings](reference.md#keeping-settings-between-sessions).

**"Cannot use port …"**
:   Another program uses the port given with `--port`. Choose another, or leave the option out.

## Data

**Fitted sizes are 10 times too small**
:   A text file in nm⁻¹ does not state its unit, so it was read as Å⁻¹. See [Formats](data.md#formats).

**χ² shows "—" (or Points shows "no dI")**
:   The file has no uncertainties, or no points lie inside the χ² window.

**Points are missing**
:   Hover over the dataset to see what was dropped and why.

**The ↻ button is greyed out**
:   The file was dropped on the page. Load it by path instead.

## Fitting

**The Fit button is greyed out**
:   Select an active dataset with dI, and tick at least one parameter.

**The fit ends at once and nothing moves**
:   A fitted parameter may start on a bound. Widen its slider range, or move the value, and fit again.

**"… is outside its fit range"**
:   Widen the slider ends for that parameter.

**The fit ends far from the data**
:   It found a local minimum. Get closer by hand, widen any tight bounds (check background first), or
    try differential evolution.

**The fit is very slow**
:   Reduce the number of polydisperse parameters, or fit them in stages.

## Guess and notebooks

**"Guess unavailable"**
:   The library is still downloading, or the download failed. Run
    `python -m sassafras.library fetch`, then press **Guess** again.

**"only … points inside the library's Q range"**
:   Guess needs at least 8 points between 0.001 and 1 Å⁻¹. Check the χ² window and the Q unit.

**The notebook is saved, but Jupyter does not open**
:   Open the file yourself from `~/sassafras_notebooks` (or the `--notebook-dir` folder). The reason is
    in `.sassafras_jupyter.log` in the same folder.

## Reporting a problem

Check the [open issues](https://github.com/SasView/sassafras/issues) first. In a new one, include the
output of `sassafras --check yourfile`, the model name, and a data file with any private metadata
removed.
