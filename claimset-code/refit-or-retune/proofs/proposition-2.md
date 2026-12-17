# Proposition 2 and Corollary 2.1: distance between the point forecasts of two models

Lab record: plan PL2, statement H3, which holds both the proposition and the corollary. Definitions are cited by their terms in the record: TM2 point forecast, TM3 mean squared error, TM4 population structure of a model, TM5 decomposition of the observation. Equation (1.1) is that of Proposition 1 (H1).

## Proposition 2

For two models $(a)$ and $(b)$ at the same origin, let $\big(s^{(a)}\big)^2=\frac1n\big(\boldsymbol\xi^{(a)}_{t+h|t}+\boldsymbol v^{(a)}_{t+h|t}\big)'\big(\boldsymbol\xi^{(a)}_{t+h|t}+\boldsymbol v^{(a)}_{t+h|t}\big)$ be the second term of (1.1), and likewise $\big(s^{(b)}\big)^2$. The mean squared distance between their point forecasts is

$$\frac1n\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big)'\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big)=\big(s^{(a)}\big)^2+\big(s^{(b)}\big)^2-2\kappa^{(ab)}s^{(a)}s^{(b)}, \tag{2.1}$$

where

$$\kappa^{(ab)}=\frac{\frac1n\big(\boldsymbol\xi^{(a)}_{t+h|t}+\boldsymbol v^{(a)}_{t+h|t}\big)'\big(\boldsymbol\xi^{(b)}_{t+h|t}+\boldsymbol v^{(b)}_{t+h|t}\big)}{s^{(a)}s^{(b)}}\in[-1,1]$$

is the uncentred correlation across series between the errors of the two models.

The same holds for the population structures $\boldsymbol\mu^{(a)}_{t+h|t}$ and $\boldsymbol\mu^{(b)}_{t+h|t}$, with $\boldsymbol\xi$ in place of $\boldsymbol\xi+\boldsymbol v$ throughout. Equation (2.1) is the law of cosines, applied to the errors of the two models.

## Proof

Within the proof, the subscript $t+h|t$ is dropped.

**Step 1.** By the decomposition of the observation (TM5), $\hat{\boldsymbol\mu}^{(a)}=\boldsymbol\mu-\boldsymbol\xi^{(a)}-\boldsymbol v^{(a)}$, and likewise for $(b)$. Subtracting one from the other, $\boldsymbol\mu$ cancels:

$$\hat{\boldsymbol\mu}^{(a)}-\hat{\boldsymbol\mu}^{(b)}=\big(\boldsymbol\xi^{(b)}+\boldsymbol v^{(b)}\big)-\big(\boldsymbol\xi^{(a)}+\boldsymbol v^{(a)}\big).$$

**Step 2.** Multiplying this difference by its own transpose and dividing by $n$ gives three terms: $\big(s^{(a)}\big)^2$, $\big(s^{(b)}\big)^2$, and

$$-\frac2n\big(\boldsymbol\xi^{(a)}+\boldsymbol v^{(a)}\big)'\big(\boldsymbol\xi^{(b)}+\boldsymbol v^{(b)}\big).$$

**Step 3.** By the definition of $\kappa^{(ab)}$, the third term equals $-2\kappa^{(ab)}s^{(a)}s^{(b)}$, which gives (2.1). The Cauchy–Schwarz inequality gives $\kappa^{(ab)}\in[-1,1]$.

**Step 4.** For the population structures, the decomposition of the observation (TM5) gives $\boldsymbol\mu^{(a)}=\boldsymbol\mu-\boldsymbol\xi^{(a)}$, and Steps 1 to 3 apply with $\boldsymbol\xi$ in place of $\boldsymbol\xi+\boldsymbol v$. $\square$

## Corollary 2.1: models with the same MSE

If the two models have the same MSE (1.1), then $s^{(a)}=s^{(b)}=s$ and the distance (2.1) is

$$2s^2\big(1-\kappa^{(ab)}\big). \tag{2.2}$$

**Proof.** By (1.1), the MSE of each model is the same noise term plus $\big(s^{(a)}\big)^2$ or $\big(s^{(b)}\big)^2$. Equal MSEs therefore mean $s^{(a)}=s^{(b)}=s$, and (2.1) becomes $s^2+s^2-2\kappa^{(ab)}s^2$, which is (2.2). $\square$

## Example

Two series with true structure $(100,100)$. Model $(a)$ forecasts $(110,100)$ and model $(b)$ forecasts $(100,110)$. Both have $s^2=50$. They err on different series, so $\kappa^{(ab)}=0$, and their mean squared distance is $2\cdot50\cdot(1-0)=100$. If $(b)$ instead forecasts $(90,100)$, the two err on the same series in opposite directions, so $\kappa^{(ab)}=-1$ and the distance is $200$. If $(b)$ forecasts $(110,100)$, then $\kappa^{(ab)}=1$ and the distance is $0$. All of these forecasts have the same MSE.
