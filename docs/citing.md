# Cite this software

If you use sassafras in published work, please cite the software below. If you used
**[Guess](guess.md)**, please also cite both the derived sassafras curve library and the upstream
SAS-55M-20k dataset and paper it is built from.

## Sassafras

> O. Hammond, *Sassafras: Small Angle Scattering Structure- And Form-factor Rapid ASsessment*,
> Zenodo, [doi:10.5281/zenodo.24041504](https://doi.org/10.5281/zenodo.24041504).

`10.5281/zenodo.24041504` is the concept DOI and always resolves to the latest release; each
release also has its own version-specific DOI on Zenodo. You can also use GitHub's **Cite this
repository** button, which reads
[`CITATION.cff`](https://github.com/SasView/sassafras/blob/main/CITATION.cff).

```bibtex
@software{hammond_sassafras,
  author    = {Hammond, Oliver},
  title     = {{Sassafras: Small Angle Scattering Structure- And Form-factor Rapid ASsessment}},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24041504},
  url       = {https://doi.org/10.5281/zenodo.24041504}
}
```

## Curve library (Guess)

The **Guess** button matches your data against a prebuilt curve library derived from SAS-55M-20k
and extended with structure-factor curves. Please cite both the derived sassafras library and the
original SAS-55M-20k paper and dataset.

### Sassafras curve library

The derived library contains the 128-point log-*I* indexes of SAS-55M-20k together with ~205,000
additional curves combining 20 particle form factors with `hardsphere` and `hayter_msa` structure
factors (MIT licence):

> O. Hammond, *sassafras curve library v1 (derived from SAS-55M-20k)* (`library-v1`), Zenodo
> (2026), [doi:10.5281/zenodo.24080759](https://doi.org/10.5281/zenodo.24080759) (concept DOI:
> [doi:10.5281/zenodo.24080758](https://doi.org/10.5281/zenodo.24080758)).

```bibtex
@dataset{hammond_sassafras_library_v1,
  author    = {Hammond, Oliver},
  title     = {{sassafras curve library v1 (derived from SAS-55M-20k)}},
  version   = {library-v1},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24080759},
  url       = {https://doi.org/10.5281/zenodo.24080759}
}
```

### Upstream SAS-55M-20k paper and dataset

The 55 form-factor curve sets (55 models × 20,000 curves; MIT licence) come from SAS-55M-20k:

> B. Yildirim, J. Doutch and J. M. Cole, "Multi-task scattering-model classification and parameter
> regression of nanostructures from small-angle scattering data", *Digital Discovery* **3**,
> 694–704 (2024), [doi:10.1039/D3DD00225J](https://doi.org/10.1039/D3DD00225J).
>
> B. Yildirim, J. Doutch and J. M. Cole, *SAS-55M-20k*, Figshare (2022),
> [doi:10.6084/m9.figshare.21716618](https://doi.org/10.6084/m9.figshare.21716618).

```bibtex
@article{yildirim2024_sasformer,
  author  = {Yildirim, Batuhan and Doutch, James and Cole, Jacqueline M.},
  title   = {Multi-task scattering-model classification and parameter regression of nanostructures from small-angle scattering data},
  journal = {Digital Discovery},
  volume  = {3},
  pages   = {694--704},
  year    = {2024},
  doi     = {10.1039/D3DD00225J}
}

@dataset{yildirim2022_sas55m20k,
  author    = {Yildirim, Batuhan and Doutch, James and Cole, Jacqueline M.},
  title     = {{SAS-55M-20k}},
  year      = {2022},
  publisher = {Figshare},
  doi       = {10.6084/m9.figshare.21716618},
  url       = {https://doi.org/10.6084/m9.figshare.21716618}
}
```

## Ecosystem packages

Sassafras is part of the [SasView](https://www.sasview.org) ecosystem and relies on
[sasmodels](https://github.com/SasView/sasmodels), [sasdata](https://github.com/SasView/sasdata),
[BUMPS](https://bumps.readthedocs.io/) (fitting) and [IQuana](https://sasview.github.io/IQuana/)
(notebook export). Consider citing them as well where your work depends on their models or fitting
engines.
