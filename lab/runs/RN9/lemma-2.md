# Lemma 2: a switch and the distance between two forecasts

Lab record: plan PL7, statements H15 (equation L2.2) and H16 (equation L2.1). Definitions are cited by their terms in the record: TM6 change between origins, TM7 mean squared revision, TM8 mean squared revision error.

## Statement

Let model $(a)$ have produced the point forecasts at origin $t-1$, and let $(b)$ be any model. Then

$$\mathrm{MSRE}^{(ab)}_{t+h}=\mathrm{MSRE}^{(aa)}_{t+h}+\frac1n\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big)'\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big)+\frac2n\big(\Delta_{\mathrm o}\boldsymbol\mu_{t+h}-\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(aa)}_{t+h}\big)'\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big), \tag{L2.1}$$

and

$$\mathrm{MSR}^{(ab)}_{t+h}=\mathrm{MSR}^{(aa)}_{t+h}+\frac1n\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big)'\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big)-\frac2n\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(aa)\prime}_{t+h}\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big). \tag{L2.2}$$

Both hold exactly, for the forecasts actually made, with no expectation taken and no condition on the models. Every term of (L2.2) can be computed at origin $t$.

## Proof

**Step 1.** By the definition of the change between origins (TM6), the revision under a switch is $\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(ab)}_{t+h}=\hat{\boldsymbol\mu}^{(b)}_{t+h|t}-\hat{\boldsymbol\mu}^{(a)}_{t+h|t-1}$. Adding and subtracting $\hat{\boldsymbol\mu}^{(a)}_{t+h|t}$ gives

$$\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(ab)}_{t+h}=\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(a)}_{t+h|t-1}\big)-\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big).$$

The first bracket is $\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(aa)}_{t+h}$ by the same definition, so

$$\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(ab)}_{t+h}=\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(aa)}_{t+h}-\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big). \tag{L2.3}$$

**Step 2.** By the definition of the mean squared revision (TM7), $\mathrm{MSR}^{(ab)}_{t+h}=\frac1n\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(ab)\prime}_{t+h}\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(ab)}_{t+h}$. Substituting (L2.3) and expanding the product gives three terms:

$$\frac1n\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(aa)\prime}_{t+h}\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(aa)}_{t+h}+\frac1n\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big)'\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big)-\frac2n\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(aa)\prime}_{t+h}\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big).$$

The first of them is $\mathrm{MSR}^{(aa)}_{t+h}$ by the same definition. This is (L2.2).

**Step 3.** By the definition of the mean squared revision error (TM8), the revision error under a switch is $\Delta_{\mathrm o}\boldsymbol\mu_{t+h}-\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(ab)}_{t+h}$. Substituting (L2.3) for the second term,

$$\Delta_{\mathrm o}\boldsymbol\mu_{t+h}-\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(ab)}_{t+h}=\big(\Delta_{\mathrm o}\boldsymbol\mu_{t+h}-\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(aa)}_{t+h}\big)+\big(\hat{\boldsymbol\mu}^{(a)}_{t+h|t}-\hat{\boldsymbol\mu}^{(b)}_{t+h|t}\big).$$

The first bracket is the revision error with model $(a)$ at both origins.

**Step 4.** $\mathrm{MSRE}^{(ab)}_{t+h}$ is the product of the left-hand side of Step 3 with its own transpose, divided by $n$ (TM8). Doing the same to the right-hand side gives three terms: the mean square of the first bracket, which is $\mathrm{MSRE}^{(aa)}_{t+h}$, the mean square of the second bracket, and twice their cross product divided by $n$. This is (L2.1).

**Step 5.** In (L2.2), $\mathrm{MSR}^{(aa)}_{t+h}$ and $\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(aa)}_{t+h}$ are made of $\hat{\boldsymbol\mu}^{(a)}_{t+h|t}$ and $\hat{\boldsymbol\mu}^{(a)}_{t+h|t-1}$, and the remaining terms of $\hat{\boldsymbol\mu}^{(a)}_{t+h|t}$ and $\hat{\boldsymbol\mu}^{(b)}_{t+h|t}$. All three are forecasts that can be produced at origin $t$. $\square$
