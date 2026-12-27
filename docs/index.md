# Sassafras

**Small Angle Scattering Structure- And Form-factor Rapid ASsessment**

Sassafras is a quick-look tool for reduced 1D SANS and SAXS data, made for checking samples while
you are still at the beamline. Load a file, pick a [sasmodels](https://github.com/SasView/sasmodels)
model, and move sliders to see at once whether it describes the data.

```bash
pip install sassafras
sassafras
```

![Sassafras with a fitted sphere and hard-sphere model](assets/quickstart-fit.png)

## Where to start

| I want to… | Go to |
|---|---|
| Install it, or prepare an offline machine | [Installation](installation.md) |
| Try it on example data in about five minutes | [Quickstart](quickstart.md) |
| Know what happens to my file on loading | [Data](data.md) |
| Add S(Q), polydispersity or a second population | [Models and parameters](models.md) |
| Fit, and judge the result | [Fitting](fitting.md) |
| Fit a contrast or concentration series together | [Several datasets](multi.md) |
| Get a suggestion for the model | [Guess](guess.md) |
| Keep, share or continue the analysis | [Saving and exporting](export.md) |
| Command-line options, files and settings | [Command line and files](reference.md) |
| Fix a problem | [Troubleshooting](troubleshooting.md) |
| Cite sassafras or the Guess curve library | [Cite this software](citing.md) |

## What it is not

Sassafras does not reduce data, fit 2D or magnetic scattering, or replace a full analysis. When a
quick check becomes a real one, [export it](export.md) as an
[IQuana](https://sasview.github.io/IQuana/) notebook, or use the same model names in
[SasView](https://www.sasview.org).

## Citing and help

Please cite sassafras ([doi:10.5281/zenodo.24041504](https://doi.org/10.5281/zenodo.24041504)).
If you used **Guess**, also cite the derived curve library
([doi:10.5281/zenodo.24080759](https://doi.org/10.5281/zenodo.24080759)) and the SAS-55M-20k paper
and dataset — see [Cite this software](citing.md) for full references and BibTeX. Questions and
bugs go to [GitHub issues](https://github.com/SasView/sassafras/issues).
