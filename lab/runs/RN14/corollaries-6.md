# Corollaries 6.1 to 6.5: special cases of Proposition 6

Lab record: plan PL6, statements H10 (Corollary 6.1), H11 (6.2), H12 (6.3), H13 (6.4) and H14 (6.5). Equations (6.1), (6.2) and (6.3) are those of Proposition 6 (H7, H8). Definitions are cited by their terms in the record: TM9 estimation variance and persistence.

In all five, model $(a)$ has produced the point forecasts at origin $t-1$, model $(b)$ is a given model, not selected from the data, and re-tuning that switches to model $(b)$ at origin $t$ is compared with re-estimating model $(a)$.

## Corollary 6.1: equal estimation variances

If $\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)$, $\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)$ and $\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)$ are equal to the same $\mathrm V$, then re-tuning changes the expected MSE by the difference in misspecification alone,

$$\frac1n\boldsymbol\xi^{(b)\prime}_{t+h|t}\boldsymbol\xi^{(b)}_{t+h|t}-\frac1n\boldsymbol\xi^{(a)\prime}_{t+h|t}\boldsymbol\xi^{(a)}_{t+h|t},$$

and the estimation part (6.3) of its change in the expected MSRE is

$$2\mathrm V\big(\rho^{(aa)}_{t+h}-\rho^{(ab)}_{t+h}\big). \tag{6.4}$$

**Proof.** In (6.1) the difference in estimation variance is $\mathrm V-\mathrm V=0$, which leaves the difference in misspecification. Setting the three variances to $\mathrm V$ in (6.3) gives

$$\mathrm V-\mathrm V-2\sqrt{\mathrm V}\Big(\rho^{(ab)}_{t+h}\sqrt{\mathrm V}-\rho^{(aa)}_{t+h}\sqrt{\mathrm V}\Big)=-2\mathrm V\big(\rho^{(ab)}_{t+h}-\rho^{(aa)}_{t+h}\big),$$

which is (6.4). $\square$

## Corollary 6.2: equal estimation variances and equal persistence

If the three estimation variances are equal and $\rho^{(ab)}_{t+h}=\rho^{(aa)}_{t+h}$, then re-tuning changes the expected MSRE by (6.2) alone, the gap between the two models plus the interaction with the new information.

**Proof.** By Corollary 6.1, the estimation part of the change is (6.4), and with equal persistence (6.4) is zero. The change in the expected MSRE is the sum of (6.2) and (6.3), so (6.2) is what remains. $\square$

## Corollary 6.3: no change in model (a)'s misspecification error

If $\Delta_{\mathrm o}\boldsymbol\xi^{(aa)}_{t+h}=\mathbf 0$, then re-tuning changes the expected MSRE by the gap between the two models plus the estimation part (6.3):

$$\frac1n\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)'\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)+\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)-\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)-2\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}\left(\rho^{(ab)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)}-\rho^{(aa)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)}\right).$$

**Proof.** The interaction in (6.2) is $\frac2n\Delta_{\mathrm o}\boldsymbol\xi^{(aa)\prime}_{t+h}\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)$, which is zero when $\Delta_{\mathrm o}\boldsymbol\xi^{(aa)}_{t+h}=\mathbf 0$. Only the gap is left of (6.2), and adding (6.3) gives the expression. $\square$

## Corollary 6.4: same misspecification errors

If $\boldsymbol\xi^{(b)}_{t+h|t}=\boldsymbol\xi^{(a)}_{t+h|t}$, then re-tuning changes the expected MSE by the difference in estimation variance, $\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)-\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)$, and the expected MSRE by (6.3).

**Proof.** With equal misspecification errors, the two terms of the difference in misspecification in (6.1) are the same and cancel, which leaves the difference in estimation variance. In (6.2), both the gap and the interaction contain $\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}=\mathbf 0$, so (6.2) is zero and the change in the expected MSRE is (6.3). $\square$

## Corollary 6.5: equally accurate models with equal estimation variances

If the three estimation variances are equal and the two models have the same expected MSE at origin $t$, then re-tuning leaves the expected MSE unchanged, and the gap in (6.2) is

$$\frac1n\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)'\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)=\frac2n\boldsymbol\xi^{(a)\prime}_{t+h|t}\boldsymbol\xi^{(a)}_{t+h|t}\big(1-\kappa^{(ab)}\big), \tag{6.5}$$

where

$$\kappa^{(ab)}=\frac{\boldsymbol\xi^{(a)\prime}_{t+h|t}\boldsymbol\xi^{(b)}_{t+h|t}}{\sqrt{\boldsymbol\xi^{(a)\prime}_{t+h|t}\boldsymbol\xi^{(a)}_{t+h|t}\;\boldsymbol\xi^{(b)\prime}_{t+h|t}\boldsymbol\xi^{(b)}_{t+h|t}}}$$

is the uncentred correlation across series between the misspecification errors of the two models.

**Proof.** Within the proof, the subscript $t+h|t$ is dropped.

*Step 1.* The change in the expected MSE is the difference between the expected MSEs of the two models, which is zero by assumption. By (6.1) with equal estimation variances, this change is $\frac1n\boldsymbol\xi^{(b)\prime}\boldsymbol\xi^{(b)}-\frac1n\boldsymbol\xi^{(a)\prime}\boldsymbol\xi^{(a)}$, so

$$\boldsymbol\xi^{(b)\prime}\boldsymbol\xi^{(b)}=\boldsymbol\xi^{(a)\prime}\boldsymbol\xi^{(a)}.$$

*Step 2.* Expanding the product in the gap,

$$\frac1n\big(\boldsymbol\xi^{(b)}-\boldsymbol\xi^{(a)}\big)'\big(\boldsymbol\xi^{(b)}-\boldsymbol\xi^{(a)}\big)=\frac1n\boldsymbol\xi^{(b)\prime}\boldsymbol\xi^{(b)}+\frac1n\boldsymbol\xi^{(a)\prime}\boldsymbol\xi^{(a)}-\frac2n\boldsymbol\xi^{(a)\prime}\boldsymbol\xi^{(b)},$$

and by Step 1 the first two terms add up to $\frac2n\boldsymbol\xi^{(a)\prime}\boldsymbol\xi^{(a)}$.

*Step 3.* By Step 1, the square root in the definition of $\kappa^{(ab)}$ is $\boldsymbol\xi^{(a)\prime}\boldsymbol\xi^{(a)}$, so $\boldsymbol\xi^{(a)\prime}\boldsymbol\xi^{(b)}=\kappa^{(ab)}\boldsymbol\xi^{(a)\prime}\boldsymbol\xi^{(a)}$. Substituting this into the last term of Step 2 gives (6.5). $\square$

**Remark.** $\kappa^{(ab)}$ is defined when $\boldsymbol\xi^{(a)\prime}_{t+h|t}\boldsymbol\xi^{(a)}_{t+h|t}>0$. If it is zero, then by Step 1 both models are correctly specified at origin $t$ and the gap is zero. Equation (6.5) is Corollary 2.1 applied to the population structures of the two models, because $\boldsymbol\mu^{(a)}_{t+h|t}-\boldsymbol\mu^{(b)}_{t+h|t}=\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}$.
