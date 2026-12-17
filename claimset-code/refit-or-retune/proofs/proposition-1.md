# Proposition 1: components of the MSE

Lab record: plan PL1, statements H1 (equation 1.1) and H2 (equation 1.2). Definitions are cited by their terms in the record: TM1 true structure, TM2 point forecast, TM3 mean squared error, TM5 decomposition of the observation, TM9 estimation variance and persistence.

## Statement

For model $(a)$ and given its point forecasts,

$$\mathrm{MSE}^{(a)}_{t+h|t}=\frac1n\sum_{i=1}^n\sigma^2_{i,t+h|t}+\frac1n\big(\boldsymbol\xi^{(a)}_{t+h|t}+\boldsymbol v^{(a)}_{t+h|t}\big)'\big(\boldsymbol\xi^{(a)}_{t+h|t}+\boldsymbol v^{(a)}_{t+h|t}\big). \tag{1.1}$$

Taking the expectation over the parameter uncertainty as well gives the expected MSE,

$$\mathrm E\big(\mathrm{MSE}^{(a)}_{t+h|t}\big)=\frac1n\sum_{i=1}^n\sigma^2_{i,t+h|t}+\frac1n\boldsymbol\xi^{(a)\prime}_{t+h|t}\boldsymbol\xi^{(a)}_{t+h|t}+\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big), \tag{1.2}$$

the sum of a noise term, a misspecification term and the estimation variance. This is the standard decomposition of the expected prediction error into irreducible error, squared bias and variance (Hastie, Tibshirani and Friedman, 2009), written in the errors of the decomposition of the observation.

## Proof

Within the proof, the subscript $t+h|t$ and the superscript $(a)$ are dropped.

**Step 1.** By the decomposition of the observation (TM5), $e_i=\eta_i+\xi_i+v_i$. Squaring,

$$e_i^2=\eta_i^2+2\eta_i(\xi_i+v_i)+(\xi_i+v_i)^2 .$$

Given the point forecasts, $\xi_i+v_i$ is not random. Taking the expectation over the future values, $\mathrm E(\eta_i)=0$ and $\mathrm E(\eta_i^2)=\sigma^2_i$ by the definition of the true structure (TM1), so $\mathrm E(e_i^2)=\sigma^2_i+(\xi_i+v_i)^2$. Averaging over the series, as in the definition of the mean squared error (TM3), gives (1.1).

**Step 2.** Expanding the last term of (1.1),

$$\frac1n(\boldsymbol\xi+\boldsymbol v)'(\boldsymbol\xi+\boldsymbol v)=\frac1n\boldsymbol\xi'\boldsymbol\xi+\frac2n\boldsymbol\xi'\boldsymbol v+\frac1n\boldsymbol v'\boldsymbol v .$$

Taking the expectation over the parameter uncertainty, $\boldsymbol\xi$ is not random and $\mathrm E(\boldsymbol v)=\mathbf 0$ by the decomposition of the observation (TM5), so the middle term vanishes. The expectation of the last term is $\mathrm V(\boldsymbol v)$ by the definition of the estimation variance (TM9). The noise term does not depend on the forecasts. This gives (1.2). $\square$
