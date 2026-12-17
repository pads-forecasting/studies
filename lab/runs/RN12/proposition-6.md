# Proposition 6: gain and cost of re-tuning

Lab record: plan PL5, statements H7 (equation 6.1), H8 (equations 6.2 and 6.3) and H9 (part 3). Definitions are cited by their terms in the record: TM5 decomposition of the observation, TM9 estimation variance and persistence. Equation (1.2) is that of Proposition 1 (H2), (3.2) that of Lemma 1 (H5), and (4.1) that of Proposition 4 (H6).

## Statement

Let model $(a)$ have produced the point forecasts at origin $t-1$, and let $(b)$ be a given model, not selected from the data. At origin $t$, compare re-tuning that switches to model $(b)$ with re-estimating model $(a)$.

**Part 1.** Re-tuning changes the expected MSE by

$$\underbrace{\frac1n\boldsymbol\xi^{(b)\prime}_{t+h|t}\boldsymbol\xi^{(b)}_{t+h|t}-\frac1n\boldsymbol\xi^{(a)\prime}_{t+h|t}\boldsymbol\xi^{(a)}_{t+h|t}}_{\text{difference in misspecification}}+\underbrace{\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)-\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)}_{\text{difference in estimation variance}}. \tag{6.1}$$

**Part 2.** Re-tuning changes the expected MSRE by the sum of two parts. The first comes from the misspecification errors:

$$\underbrace{\frac1n\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)'\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)}_{\text{gap between the two models}}+\underbrace{\frac2n\Delta_{\mathrm o}\boldsymbol\xi^{(aa)\prime}_{t+h}\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)}_{\text{interaction with the new information}}. \tag{6.2}$$

The second comes from the estimation errors:

$$\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)-\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)-2\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}\left(\rho^{(ab)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)}-\rho^{(aa)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)}\right). \tag{6.3}$$

**Part 3.** Let $G$ be the gap in (6.2) and

$$A=\frac1n\Delta_{\mathrm o}\boldsymbol\xi^{(aa)\prime}_{t+h}\Delta_{\mathrm o}\boldsymbol\xi^{(aa)}_{t+h}.$$

The gap $G$ is never negative, and it is zero only if the two models have the same misspecification errors at origin $t$. The interaction can have either sign, and (6.2) is at least $\sqrt G\big(\sqrt G-2\sqrt A\big)$, so it is positive whenever $G>4A$.

## Proof

Model $(b)$ is not selected from the data, so its estimation error has expectation zero, as that of model $(a)$ does (TM5), and (1.2) and (4.1) apply to both models.

**Step 1.** By (1.2), the expected MSE of each model at origin $t$ is

$$\frac1n\sum_{i=1}^n\sigma^2_{i,t+h|t}+\frac1n\boldsymbol\xi^{(a)\prime}_{t+h|t}\boldsymbol\xi^{(a)}_{t+h|t}+\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)$$

for model $(a)$, and the same with $(b)$ in place of $(a)$ for model $(b)$. The first term does not depend on the model. Subtracting the expression for $(a)$ from that for $(b)$ gives (6.1).

**Step 2.** By (4.1) with model $(a)$ at origin $t-1$ and model $(b)$ at origin $t$,

$$\mathrm E\big(\mathrm{MSRE}^{(ab)}_{t+h}\big)=\frac1n\Delta_{\mathrm o}\boldsymbol\xi^{(ab)\prime}_{t+h}\Delta_{\mathrm o}\boldsymbol\xi^{(ab)}_{t+h}+\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)+\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)-2\rho^{(ab)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)},$$

and by (4.1) with model $(a)$ at both origins,

$$\mathrm E\big(\mathrm{MSRE}^{(aa)}_{t+h}\big)=\frac1n\Delta_{\mathrm o}\boldsymbol\xi^{(aa)\prime}_{t+h}\Delta_{\mathrm o}\boldsymbol\xi^{(aa)}_{t+h}+\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)+\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)-2\rho^{(aa)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}.$$

The change in the expected MSRE is the first expression minus the second. Steps 3 and 4 take the difference of the first terms and of the remaining terms in turn.

**Step 3.** By (3.2), $\Delta_{\mathrm o}\boldsymbol\xi^{(ab)}_{t+h}=\Delta_{\mathrm o}\boldsymbol\xi^{(aa)}_{t+h}+\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)$. Multiplying the right-hand side by its own transpose and dividing by $n$,

$$\frac1n\Delta_{\mathrm o}\boldsymbol\xi^{(ab)\prime}_{t+h}\Delta_{\mathrm o}\boldsymbol\xi^{(ab)}_{t+h}=\frac1n\Delta_{\mathrm o}\boldsymbol\xi^{(aa)\prime}_{t+h}\Delta_{\mathrm o}\boldsymbol\xi^{(aa)}_{t+h}+\frac1n\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)'\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)+\frac2n\Delta_{\mathrm o}\boldsymbol\xi^{(aa)\prime}_{t+h}\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big).$$

The first term on the right is the first term of $\mathrm E\big(\mathrm{MSRE}^{(aa)}_{t+h}\big)$ in Step 2. Subtracting it leaves (6.2).

**Step 4.** In the remaining terms of Step 2, $\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)$ appears in both expressions and cancels in the difference, which leaves

$$\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)-\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)-2\rho^{(ab)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}+2\rho^{(aa)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}.$$

Both square roots contain $\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)$. Taking $2\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}$ out of the last two terms gives (6.3).

**Step 5.** $G$ is a sum of squares divided by $n$, so $G\ge0$, and it is zero only if every element of $\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}$ is zero. The interaction changes sign when $\Delta_{\mathrm o}\boldsymbol\xi^{(aa)}_{t+h}$ does, so it can have either sign.

**Step 6.** By the Cauchy–Schwarz inequality,

$$\left|\frac1n\Delta_{\mathrm o}\boldsymbol\xi^{(aa)\prime}_{t+h}\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big)\right|\le\sqrt{A\,G},$$

so the interaction is at least $-2\sqrt{AG}$, and (6.2) is at least

$$G-2\sqrt{AG}=\sqrt G\big(\sqrt G-2\sqrt A\big).$$

If $G>4A$, then $G>0$ and $\sqrt G>2\sqrt A$, so both factors are positive. $\square$
