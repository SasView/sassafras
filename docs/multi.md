# Several datasets (Multi)

**Multi** applies one model to all ticked datasets at once: a contrast or concentration series, or
SANS with SAXS. Parameters can be shared, separate or linked.

![Joint fit of a simulated core-shell contrast series](assets/multi.png)

*Simulated core–shell spheres in three H₂O/D₂O mixtures. Size and SLDs are shared; the H₂O background
follows from the other two.*

## Setting it up

1. Load the files and tick two or more. The active one must be ticked too.
2. Choose the model, then tick **Multi**.
3. For each parameter, choose:
    * **all**: one value for every dataset.
    * **each**: a separate value per dataset. Global scale, background and solvent SLDs start this way
      (in a [Mix](models.md#mix-more-than-one-form-factor), component scales such as `A_scale` start as
      **all**).
4. Click a dataset's radio button to edit its own values. The panel shows which one you are editing.
5. Tick **Fit**, tick the parameters to vary, and press **Fit** for one joint fit.

χ²/N now covers all ticked datasets. Hover over it to see each one. The χ² window applies to all of
them.

## Linking parameters

Press **ƒ** beside an *each* parameter to calculate it from others, using the dataset names shown in the
panel:

```text
0.8 * h2o.scale
2 * cm50.background - d2o.background
(h2o.background + d2o.background) / 2
```

You can use numbers, `dataset.parameter` (including polydispersity widths, e.g. `h2o.radius_pd`),
`+ - * /`, brackets and whole-number powers (`^` or `**`). A name without a dataset means the dataset
you are editing. As in Python, `-x^2` means `-(x^2)`.

## Tips

* Set the solvent SLD of every dataset first. Shared SLDs mean nothing until the contrasts are right.
* Backgrounds can differ a lot between contrasts. Press **bg** on each dataset, and check that the
  slider maximum leaves room for the fit.
* Every ticked dataset needs dI to run a joint fit (overlaying curves still works without it).
* Match, bg and Guess work on the active dataset only. A guessed model is then applied to all of them,
  so check the others.
* To reopen a saved Multi setup, load the data files first and the JSON second.
