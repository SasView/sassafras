# Fitting

Fits use [BUMPS](https://bumps.readthedocs.io), with the same model, resolution and χ² window as the
curve on screen.

## Running a fit

1. Get close by hand or with **Match**.
2. Tick **Fit** in the Parameters panel, then tick the parameters to vary.
3. Check the slider ends, because they are the bounds. Polydispersity widths are always bounded
   0 to 1.
4. Press **Fit**.

**Cancel** keeps the best point so far. **Undo fit** restores the values from before the fit, which
are also drawn as a dashed curve.

!!! tip "Give polydispersity a starting value"
    Type a width such as 0.1 before fitting it. A width of 0 sits on its bound, and
    Levenberg–Marquardt can then stop at once without improving anything.

## Which method

| Method | Use it when |
|---|---|
| Levenberg–Marquardt | You are already close. Fast; the default. |
| Nelder–Mead simplex | Levenberg–Marquardt gets stuck. |
| Differential evolution | You are unsure of the starting values. Slower; searches the whole range, so set sensible bounds. |
| DREAM | You want uncertainties from sampling the posterior. Slowest. |

## Reading the result

Two numbers are shown, both within the χ² window:

* **χ²/N** = Σ((I − model)/dI)² / N. Always live, for comparing settings by eye.
* **Fit χ²ᵣ** = Σ((I − model)/dI)² / (N − p), where p is the number of fitted parameters. Set by the
  last fit, and struck through once you change anything.

Each fitted value shows ±1σ. **⚑** means that it stopped at a bound.

Before you trust a fit, check that:

* **The residuals have no pattern.** A wave means that the shape is wrong, even if χ² looks fine.
* **No value is at a bound (⚑).** Widen the slider range and fit again, or ask why it wants to go there.
* **The uncertainties are small compared with the values.** `± ?` or a very large ± usually means that
  two parameters do the same job. Fix one of them.
* **The errors are realistic.** χ²ᵣ well below 1 often means that dI is too large. Well above 1 means
  a wrong model or dI too small.
* **Another start gives the same answer.** If not, the data do not decide between them.

!!! warning "Do not fit scale and SLDs together on one dataset"
    They change the intensity in the same way, so the fit cannot separate them. Fix the SLDs at known
    values, or use a contrast series with [Multi](multi.md).
