# Quickstart

This takes about five minutes and uses synthetic data: polydisperse spheres with hard-sphere
interactions. Download
[sphere_hardsphere.xml](https://raw.githubusercontent.com/SasView/sassafras/main/examples/sphere_hardsphere.xml)
(right-click, *Save link as*), then start sassafras:

```bash
sassafras -m sphere
```

A browser tab opens. The page runs on your own computer, and your data stay there.

## 1. Load the data

Drop the file on **Drop files here**. The points appear, and the background is set from the three
highest-Q points. The model is `sphere`, with its default values.

## 2. Get the model on scale

Press **Match → Scale+bg**. This solves for scale and background only; the shape does not change.
χ²/N drops to about 131. The curve misses the bump near 0.03 Å⁻¹, which a dilute sphere cannot
produce.

## 3. Add a structure factor

Choose `hardsphere` under **Structure factor S(Q)** and press **Scale+bg** again. χ²/N rises to
about 534, but the bump is now there. The radius is what is wrong: drag **radius** towards 60 Å and
watch the minima line up.

!!! note
    A better model can start with a worse χ². Judge the shape first, then the number.

## 4. Fit

1. Tick **Fit** in the Parameters panel. A tick box appears beside each parameter.
2. Tick `scale`, `background`, `radius` and `volfraction`.
3. Press **Fit**.

The radius settles near 61.5 Å with a reduced χ² of about 17. The dashed line is the curve from
before the fit. The remaining misfit is at the minima, which are too deep, as expected when
polydispersity is missing.

## 5. Add polydispersity

1. Press **PD** beside `radius` to open its polydispersity.
2. Tick the **fit** box in the same row, then press **Fit** again.

You should now have:

| Parameter | Value |
|---|---|
| radius | 61.00 ± 0.08 Å |
| radius polydispersity | 0.081 ± 0.001 |
| volfraction | 0.200 ± 0.001 |
| Fit χ²ᵣ | 0.98 |

The residuals scatter evenly around zero, mostly within ±2.

![Fitted sphere and hard-sphere model with polydispersity](assets/quickstart-fit.png)

## 6. Keep the result

* **Save** writes the model, values and fit setup to a JSON file that **Load** restores.
* **Copy to clipboard → All** copies the figure and parameter table for your logbook.
* **IQuana notebook ↗** continues the analysis in Jupyter.

Press **Stop server**, or Ctrl+C in the terminal, when you are done.

## Next

* Load your own data: [what happens on loading](data.md)
* Understand the numbers: [Fitting](fitting.md)
