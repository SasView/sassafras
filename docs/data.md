# Data

## Loading

| How | Good for |
|---|---|
| Drop files on the page, or click to browse | Single files |
| Type a file or folder path and press **Load** | Folders, and files that are still being updated |
| `sassafras run_1.xml run_2.h5` or `sassafras folder/` | Starting with data |

A folder may hold up to 50 readable files. Files loaded **by path** can be read again with **↻**, for
example while reduction is still adding statistics. Dropped files cannot.

## Formats

Sassafras reads what [sasdata](https://github.com/SasView/sasdata) reads: canSAS XML, NXcanSAS
(HDF5), ASCII and CSV, IGOR `.abs`/`.cor`, Anton Paar `.pdh` and others. 2D data are skipped.

For plain text, use the columns **Q, I, dI, dQ** in that order. dI and dQ are optional.

!!! warning "State the Q unit in text files"
    Q in nm⁻¹ is converted to Å⁻¹ whenever the file says so. In plain text and CSV files, that means a
    column header such as `Q (nm^-1)` or `Q (1/nm)`, or a row of units. A message confirms the
    conversion.

    Without a unit, Q is read as Å⁻¹. If the file is really in nm⁻¹, every length comes out 10 times too
    small. Sassafras points this out only when Q goes above 2, so add the unit to be safe.

## What is changed on loading

Points with Q ≤ 0, non-finite values or dI ≤ 0 are dropped, and the rest are sorted by Q. Hover over
the dataset to see its notes.

| If the file has no… | Then |
|---|---|
| dI | No χ², residuals or fit. **Match** still works, with relative weights. |
| dQ or slit size | The model is not smeared. The dataset is labelled *no resolution*. |

Pinhole resolution (dQ) and slit smearing (slit length, with or without a width, as in
USANS and USAXS) are applied to the model as in SasView. The label under each dataset shows which one is in use.

## Active and ticked datasets

* The **radio button** selects the *active* dataset. It supplies the Q points and resolution, and it
  is the one that χ², Match, Fit and Guess use.
* The **coloured tick box** shows or hides a dataset. Ticked datasets are drawn for comparison only,
  unless [Multi](multi.md) is on.
* **Model only** draws the model without data, on the Q grid set above the plot.

## χ² window

Type a minimum or maximum Q in **χ² window** to leave out points, for example at the beamstop or
where the background dominates. Points outside are greyed out and ignored by χ², Match, Fit and
Guess. Leave a box empty for no limit.

## Plot types

| Plot | Axes | Shows |
|---|---|---|
| I(Q) | I against Q, log or linear | General use |
| Kratky | Q²I against Q | Compact or unfolded shapes |
| Guinier | ln I against Q² | Whether the low-Q region is linear |

These change the display only. In particular, the Guinier plot does not report an R<sub>g</sub>. Drag
to zoom, double-click to reset, and hover to read values.
