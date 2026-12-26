# Models and parameters

## Choosing a model

Type in **Filter models…** and press Enter, or use the list. All 1D non-magnetic sasmodels form
factors are there, under their sasmodels names, along with standalone structure factors under
*Structure factor only*. The
[SasView model documentation](https://www.sasview.org/docs/user/qtgui/Perspectives/Fitting/models/index.html)
describes the equations and parameters.

Shared parameters, such as radius, keep their value when you change model. **Defaults** restores the
sasmodels defaults.

## Setting values

* Drag the slider or type a value. Typing a value outside the slider widens the slider (within
  sasmodels' physical limits).
* The boxes at each end of the slider set its range. They are also the **fit bounds**.
* **log** makes the slider logarithmic, which suits scale and sizes.
* A coloured name means the value differs from the default.

Lengths are in Å and scattering length densities (SLDs) in 10⁻⁶ Å⁻².

## Match

| Button | What it does |
|---|---|
| **Scale** | Solves for scale, keeping the background |
| **Scale+bg** | Solves for scale and background together |
| **bg** | Sets background to the mean of the three highest-Q points |

Match never changes the shape, so use it after each change of model.

!!! tip "Scale and contrast"
    Scale, volume fraction and SLD contrast all multiply the intensity. If your data are in cm⁻¹ and
    the SLDs are right, scale is the volume fraction for a form factor alone, and should be near 1
    when S(Q) supplies `volfraction`. With default SLDs, scale has no physical meaning.

## Polydispersity

Press **PD** beside a size to open its distribution (`gaussian`, `lognormal`, `schulz`, `rectangle`,
`uniform` or `boltzmann`). The width is σ/mean, so 0.1 means 10 %. The button stays lit while the
width is above 0. Several polydisperse parameters at once can be slow.

## Structure factor S(Q)

Choose an S(Q) to model interactions between particles, such as `hardsphere` or `hayter_msa` (charged
particles). It is unavailable for models that already contain interactions or have no finite particle.

| Parameter | Meaning |
|---|---|
| `volfraction` | Volume fraction used by S(Q) and as a prefactor to the intensity |
| `radius_effective_mode` | How the interaction radius is found. *unconstrained* uses `radius_effective`; the other choices calculate it from the particle and disable that control. |
| `structure_factor_mode` | *P\*S*, or the β approximation *P\*(1+beta\*(S-1))* for polydisperse or non-spherical particles |

## Mix: more than one form factor

Tick **Mix** to add up to four form factors, for example particles plus a `power_law` for low-Q
scattering. There is one overall scale and background, and each component has its own scale
(**scale ₁**, **scale ₂**, …). Other parameters of extra components are numbered (**radius ₂**,
**power ₂**, …). Only the first component can have an S(Q).

In saved files, fits and notebooks, components use the sasmodels prefixes `A_`, `B_`, `C_` and `D_`.

## Comparing curves

**Pin** keeps the current curve as a dashed line, with its χ²/N, while you try something else.
**Unpin** removes it.
