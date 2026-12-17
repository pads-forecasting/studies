# Proposition 4 and Corollary 4.1: components of the expected MSRE

Lab record: plan PL4, statement H6, which holds both the proposition and the corollary. Definitions are cited by their terms in the record: TM5 decomposition of the observation, TM6 change between origins, TM8 mean squared revision error, TM9 estimation variance and persistence.

## Proposition 4

With model $(a)$ at origin $t-1$ and model $(b)$ at origin $t$, taking the expectation over the parameter uncertainty at both origins,

$$\mathrm E\big(\mathrm{MSRE}^{(ab)}_{t+h}\big)=\frac1n\Delta_{\mathrm o}\boldsymbol\xi^{(ab)\prime}_{t+h}\Delta_{\mathrm o}\boldsymbol\xi^{(ab)}_{t+h}+\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)+\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)-2\rho^{(ab)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}. \tag{4.1}$$

The first term is the change in misspecification error, and the other three are the change in estimation error. This second part of (4.1) is the variance of the difference between two correlated errors.

## Proof

Within the proof, the subscript $t+h$ and the superscript $(ab)$ on $\Delta_{\mathrm o}$ are dropped.

**Step 1.** Expanding the product in the definition of the mean squared revision error (TM8),

$$\mathrm{MSRE}=\frac1n\Delta_{\mathrm o}\boldsymbol\xi'\Delta_{\mathrm o}\boldsymbol\xi+\frac2n\Delta_{\mathrm o}\boldsymbol\xi'\Delta_{\mathrm o}\boldsymbol v+\frac1n\Delta_{\mathrm o}\boldsymbol v'\Delta_{\mathrm o}\boldsymbol v .$$

**Step 2.** By the decomposition of the observation (TM5), the misspecification errors are not random, so $\Delta_{\mathrm o}\boldsymbol\xi$ is not random, and both estimation errors have expectation zero, so $\mathrm E(\Delta_{\mathrm o}\boldsymbol v)=\mathbf 0$. The expectation of the first term is therefore the term itself, and that of the second is zero.

**Step 3.** By the definition of the change between origins (TM6), $\Delta_{\mathrm o}\boldsymbol v=\boldsymbol v^{(b)}_{t+h|t}-\boldsymbol v^{(a)}_{t+h|t-1}$. Multiplying it by its own transpose, dividing by $n$ and taking the expectation,

$$\frac1n\mathrm E\big(\Delta_{\mathrm o}\boldsymbol v'\Delta_{\mathrm o}\boldsymbol v\big)=\frac1n\mathrm E\big(\boldsymbol v^{(b)\prime}_{t+h|t}\boldsymbol v^{(b)}_{t+h|t}\big)+\frac1n\mathrm E\big(\boldsymbol v^{(a)\prime}_{t+h|t-1}\boldsymbol v^{(a)}_{t+h|t-1}\big)-\frac2n\mathrm E\big(\boldsymbol v^{(b)\prime}_{t+h|t}\boldsymbol v^{(a)}_{t+h|t-1}\big).$$

By the definition of the estimation variance and persistence (TM9), the first two terms are the two estimation variances, and the third is $2\rho^{(ab)}_{t+h}$ times the square root of their product. Together with Step 2 this gives (4.1). $\square$

## Corollary 4.1: equal estimation variances

If the two estimation variances in (4.1) are equal to the same $\mathrm V$, the change in estimation error is

$$2\mathrm V\big(1-\rho^{(ab)}_{t+h}\big). \tag{4.2}$$

**Proof.** Setting both variances to $\mathrm V$ in (4.1), the last three terms become $\mathrm V+\mathrm V-2\rho^{(ab)}_{t+h}\mathrm V$, which is (4.2). $\square$
