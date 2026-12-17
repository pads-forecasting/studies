# Lemma 1: components of the revision

Lab record: plan PL3, statements H4 (equation 3.1) and H5 (equation 3.2). Definitions are cited by their terms in the record: TM5 decomposition of the observation, TM6 change between origins, TM7 mean squared revision, TM8 mean squared revision error.

## Statement

With model $(a)$ at origin $t-1$ and model $(b)$ at origin $t$,

$$\mathrm{MSR}^{(ab)}_{t+h}=\frac1n\Delta_{\mathrm o}\boldsymbol\mu_{t+h}'\Delta_{\mathrm o}\boldsymbol\mu_{t+h}+\mathrm{MSRE}^{(ab)}_{t+h}-\frac2n\Delta_{\mathrm o}\boldsymbol\mu_{t+h}'\big(\Delta_{\mathrm o}\boldsymbol\xi^{(ab)}_{t+h}+\Delta_{\mathrm o}\boldsymbol v^{(ab)}_{t+h}\big), \tag{3.1}$$

and the change in misspecification error is what it would be with model $(a)$ at both origins, plus the difference between the two models at origin $t$:

$$\Delta_{\mathrm o}\boldsymbol\xi^{(ab)}_{t+h}=\Delta_{\mathrm o}\boldsymbol\xi^{(aa)}_{t+h}+\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big). \tag{3.2}$$

## Proof

**Step 1.** By the definition of the mean squared revision error (TM8), the revision error is $\Delta_{\mathrm o}\boldsymbol\mu_{t+h}-\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(ab)}_{t+h}=\Delta_{\mathrm o}\boldsymbol\xi^{(ab)}_{t+h}+\Delta_{\mathrm o}\boldsymbol v^{(ab)}_{t+h}$, so

$$\Delta_{\mathrm o}\hat{\boldsymbol\mu}^{(ab)}_{t+h}=\Delta_{\mathrm o}\boldsymbol\mu_{t+h}-\big(\Delta_{\mathrm o}\boldsymbol\xi^{(ab)}_{t+h}+\Delta_{\mathrm o}\boldsymbol v^{(ab)}_{t+h}\big).$$

**Step 2.** Multiplying the right-hand side by its own transpose and dividing by $n$ gives three terms: the mean square of $\Delta_{\mathrm o}\boldsymbol\mu_{t+h}$, the mean square of the revision error, which is $\mathrm{MSRE}^{(ab)}_{t+h}$ by its definition (TM8), and minus twice their cross product. By the definition of the mean squared revision (TM7), the left-hand side gives $\mathrm{MSR}^{(ab)}_{t+h}$. This is (3.1).

**Step 3.** By the definition of the change between origins (TM6), $\Delta_{\mathrm o}\boldsymbol\xi^{(ab)}_{t+h}=\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t-1}$. Adding and subtracting $\boldsymbol\xi^{(a)}_{t+h|t}$ gives

$$\big(\boldsymbol\xi^{(a)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t-1}\big)+\big(\boldsymbol\xi^{(b)}_{t+h|t}-\boldsymbol\xi^{(a)}_{t+h|t}\big),$$

and the first bracket is $\Delta_{\mathrm o}\boldsymbol\xi^{(aa)}_{t+h}$. This is (3.2). $\square$

## Illustration: under- and over-reaction

Suppose the point forecasts are revised by a fixed share $c$ of the revision of the true structure, $\Delta_{\mathrm o}\hat{\boldsymbol\mu}_{t+h}=c\,\Delta_{\mathrm o}\boldsymbol\mu_{t+h}$. Writing $m=\frac1n\Delta_{\mathrm o}\boldsymbol\mu_{t+h}'\Delta_{\mathrm o}\boldsymbol\mu_{t+h}$, the revision error is $(1-c)\Delta_{\mathrm o}\boldsymbol\mu_{t+h}$, so

$$\mathrm{MSR}=c^2m,\qquad\mathrm{MSRE}=(1-c)^2m .$$

Forecasts that never react ($c=0$) have no revision but a revision error of $m$. Forecasts that react twice as much as they should ($c=2$) have the same revision error, with four times the revision of the true structure. Only $c=1$ has no revision error.
