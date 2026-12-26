# Guess

**Guess** suggests models when you do not know where to start. It compares the active dataset, within
the χ² window, with about 1.3 million simulated curves. It then lists the six closest models and loads
the best one with starting values.

![Guess results for the quickstart data](assets/guess.png){ width="360" }

The number is the χ²/N of each model's closest curve; lower is better. Click another row to load that
model instead.

## It ranks shapes, not truths

The list above is for the [quickstart](quickstart.md) data, which were simulated as polydisperse
spheres with hard-sphere interactions. `fuzzy_sphere@hardsphere` comes first and the correct model,
`sphere@hardsphere`, third. A fuzzy surface and polydispersity both smooth the minima, so the curves
look alike.

Use the list as a set of candidates, then decide with what you know about the sample. Take
particular care with:

* **Featureless data or a narrow Q range.** Many models fit about equally. Treat rows with similar
  χ²/N as equivalent.
* **Samples outside the library.** Mixtures, other S(Q) and features outside 0.001–1 Å⁻¹ still get a
  closest match, which may be meaningless.
* **Strong smearing.** Library curves are not smeared, which favours polydisperse or smoother models.
* **Contrast-dependent shapes**, such as core–shell or bicelle. SLDs are not stored, so set them
  yourself.
* **Models with many parameters.** These are sampled sparsely, so they can rank too low. Equally,
  nothing penalises complexity, so a flexible model can beat a simpler correct one.

## A good routine

1. Set the χ² window to leave out bad points.
2. Press **Guess**, and rule out any models that make no sense for the sample.
3. Try the rest in turn, using **Pin** to compare them.
4. Set the real SLDs, press **Scale+bg**, and [fit](fitting.md).

## How it works

Each library curve is interpolated onto your Q points and given its own best scale and background, so
only the shape counts. Curves are ranked by χ²/N. For the model that is loaded, **Mix** is switched
off and the parameters of its three closest curves are tried with a few polydispersity widths and
improved with a short fit (skipped when the dataset has no dI).

## The curve library

The library holds [SAS-55M-20k](https://doi.org/10.6084/m9.figshare.21716618) (55 models × 20,000
curves; MIT licence; [doi:10.6084/m9.figshare.21716618](https://doi.org/10.6084/m9.figshare.21716618)),
plus 20 particle models combined with `hardsphere` and `hayter_msa`. The derived library is archived
on Zenodo ([doi:10.5281/zenodo.24080759](https://doi.org/10.5281/zenodo.24080759)), is about 290 MB,
and downloads once in the background. If that did not work, run `python -m sassafras.library fetch`
and press **Guess** again.

If you use **Guess**, please cite both the derived sassafras curve library and the upstream
SAS-55M-20k paper and dataset:

> O. Hammond, *sassafras curve library v1 (derived from SAS-55M-20k)*, Zenodo (2026),
> [doi:10.5281/zenodo.24080759](https://doi.org/10.5281/zenodo.24080759).
>
> B. Yildirim, J. Doutch and J. M. Cole, *Digital Discovery* **3**, 694–704 (2024),
> [doi:10.1039/D3DD00225J](https://doi.org/10.1039/D3DD00225J); dataset
> [doi:10.6084/m9.figshare.21716618](https://doi.org/10.6084/m9.figshare.21716618).

See [Cite this software](citing.md#curve-library-guess) for full references and BibTeX.
