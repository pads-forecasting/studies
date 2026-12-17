# Proposition 7 and Corollary 7.1: persistence under re-estimating and re-tuning

Lab record: plan PL8, statements H17 (Proposition 7) and H18 (Corollary 7.2). Definitions are cited by their terms in the record: TM9 estimation variance and persistence, TM11 estimation error that averages over observations. Equation (4.1) is that of Proposition 4 (H6), and (6.3) that of Proposition 6 (H8).

## Proposition 7

Suppose the estimation errors of models $(a)$ and $(b)$ average over observations (TM11), with $m_t=m_{t-1}+1$ observations at origin $t$. Let

$$c^{(ab)}=\frac{\mathrm E\big(\boldsymbol v^{(a)\prime}_{t+h|t}\boldsymbol v^{(b)}_{t+h|t}\big)}{\sqrt{\mathrm E\big(\boldsymbol v^{(a)\prime}_{t+h|t}\boldsymbol v^{(a)}_{t+h|t}\big)\mathrm E\big(\boldsymbol v^{(b)\prime}_{t+h|t}\boldsymbol v^{(b)}_{t+h|t}\big)}} \tag{7.2}$$

be the correlation, pooled across series, between their estimation errors at origin $t$. Then:

1. The estimation variance falls with the extra observation:
$$\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)=\frac{m_t}{m_{t-1}}\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big). \tag{7.1}$$
2. The persistence under re-estimating is
$$\rho^{(aa)}_{t+h}=\sqrt{\frac{m_{t-1}}{m_t}}. \tag{7.3}$$
3. The persistence under re-tuning that switches from model $(a)$ to model $(b)$ is
$$\rho^{(ab)}_{t+h}=\sqrt{\frac{m_{t-1}}{m_t}}\;c^{(ab)}\le\rho^{(aa)}_{t+h}. \tag{7.4}$$

## Proof

Within the proof, let $q^{(ab)}=\frac1n\mathrm E\big(\boldsymbol v^{(a)\prime}_{j,t+h}\boldsymbol v^{(b)}_{j,t+h}\big)$, which is the same for every observation $j$ (TM11). The models $(a)$ and $(b)$ may be the same model, which gives $q^{(aa)}$ and $q^{(bb)}$. The estimation variances are taken to be positive, so that the correlations are defined.

**Step 1.** Take the estimation error of model $(a)$ from the first $k$ observations and that of model $(b)$ from the first $l$ observations, with $k\le l$. By TM11 each is an average of contributions, so their cross moment is

$$\frac1n\mathrm E\left(\Big(\frac1k\sum_{i=1}^k\boldsymbol v^{(a)}_{i,t+h}\Big)'\Big(\frac1l\sum_{j=1}^l\boldsymbol v^{(b)}_{j,t+h}\Big)\right)=\frac1{kl}\sum_{i=1}^k\sum_{j=1}^l\frac1n\mathrm E\big(\boldsymbol v^{(a)\prime}_{i,t+h}\boldsymbol v^{(b)}_{j,t+h}\big).$$

The contributions of different observations are uncorrelated and have expectation zero, so every term with $i\ne j$ is zero. The terms with $i=j$ are each $q^{(ab)}$, and there are $k$ of them because $k\le l$. Therefore

$$\frac1n\mathrm E\left(\Big(\frac1k\sum_{i=1}^k\boldsymbol v^{(a)}_{i,t+h}\Big)'\Big(\frac1l\sum_{j=1}^l\boldsymbol v^{(b)}_{j,t+h}\Big)\right)=\frac{k\,q^{(ab)}}{kl}=\frac{q^{(ab)}}{l}. \tag{7.5}$$

The cross moment depends only on the larger of the two numbers of observations.

**Step 2.** By the definition of the estimation variance (TM9) and (7.5) with both models equal to $(a)$ and $k=l$,

$$\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)=\frac{q^{(aa)}}{m_t},\qquad\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)=\frac{q^{(aa)}}{m_{t-1}}.$$

Dividing the second by the first gives $m_t/m_{t-1}$, which is (7.2).

**Step 3.** The numerator of $\rho^{(aa)}_{t+h}$ (TM9), divided by $n$, is the cross moment of the estimation errors of model $(a)$ from $m_{t-1}$ and from $m_t$ observations. By (7.5) with $k=m_{t-1}$ and $l=m_t$ it is $q^{(aa)}/m_t$. Dividing by the square root of the product of the two variances of Step 2,

$$\rho^{(aa)}_{t+h}=\frac{q^{(aa)}/m_t}{\sqrt{\dfrac{q^{(aa)}}{m_t}\cdot\dfrac{q^{(aa)}}{m_{t-1}}}}=\frac{\sqrt{m_t\,m_{t-1}}}{m_t}=\sqrt{\frac{m_{t-1}}{m_t}},$$

which is (7.3).

**Step 4.** In (7.1), divided by $n$ in the numerator and the denominator, both errors come from $m_t$ observations. By (7.5) the numerator is $q^{(ab)}/m_t$ and the two variances are $q^{(aa)}/m_t$ and $q^{(bb)}/m_t$, so

$$c^{(ab)}=\frac{q^{(ab)}}{\sqrt{q^{(aa)}q^{(bb)}}}.$$

**Step 5.** The numerator of $\rho^{(ab)}_{t+h}$, divided by $n$, is the cross moment of the estimation error of model $(a)$ from $m_{t-1}$ observations and that of model $(b)$ from $m_t$ observations, which is $q^{(ab)}/m_t$ by (7.5). The variances are $q^{(bb)}/m_t$ and $q^{(aa)}/m_{t-1}$, so

$$\rho^{(ab)}_{t+h}=\frac{q^{(ab)}/m_t}{\sqrt{\dfrac{q^{(bb)}}{m_t}\cdot\dfrac{q^{(aa)}}{m_{t-1}}}}=\frac{q^{(ab)}}{\sqrt{q^{(aa)}q^{(bb)}}}\cdot\frac{\sqrt{m_t\,m_{t-1}}}{m_t}=c^{(ab)}\sqrt{\frac{m_{t-1}}{m_t}},$$

using Step 4 in the last equality. A correlation is at most one, so $c^{(ab)}\le1$, and by (7.3) $\rho^{(ab)}_{t+h}\le\rho^{(aa)}_{t+h}$. This is (7.4). $\square$

## Corollary 7.1: the estimation part of the cost of a switch

Under the conditions of Proposition 7, let model $(a)$ have produced the point forecasts at origin $t-1$. Under re-estimating model $(a)$ at origin $t$, the estimation part of the expected MSRE (4.1) is

$$\frac1{m_{t-1}}\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big).$$

Re-tuning that switches to a given model $(b)$ changes it by

$$\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)+\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)-2c^{(ab)}\sqrt{\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)}=\frac1n\mathrm E\Big(\big(\boldsymbol v^{(b)}_{t+h|t}-\boldsymbol v^{(a)}_{t+h|t}\big)'\big(\boldsymbol v^{(b)}_{t+h|t}-\boldsymbol v^{(a)}_{t+h|t}\big)\Big)\ge0. \tag{7.6}$$

## Proof

**Step 1.** With model $(a)$ at both origins, the estimation part of (4.1) is

$$\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)+\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)-2\rho^{(aa)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}.$$

By (7.2), the square root is $\sqrt{m_t/m_{t-1}}\;\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)$, and multiplying it by $\rho^{(aa)}_{t+h}$ from (7.3) gives $\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)$. Substituting this and (7.2),

$$\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)+\frac{m_t}{m_{t-1}}\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)-2\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)=\frac{m_t-m_{t-1}}{m_{t-1}}\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)=\frac1{m_{t-1}}\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big),$$

because $m_t-m_{t-1}=1$.

**Step 2.** The change in the estimation part under re-tuning is (6.3):

$$\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)-\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)-2\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}\left(\rho^{(ab)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)}-\rho^{(aa)}_{t+h}\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)}\right).$$

By (7.2), $\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t-1}\big)}=\sqrt{m_t/m_{t-1}}\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)}$. Multiplying it by $\rho^{(ab)}_{t+h}$ from (7.4) gives $c^{(ab)}\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)}$, and by $\rho^{(aa)}_{t+h}$ from (7.3) gives $\sqrt{\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)}$. Substituting both,

$$\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)-\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)-2c^{(ab)}\sqrt{\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)}+2\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big),$$

and collecting the second and the last terms gives the left-hand side of (7.6).

**Step 3.** Expanding the product on the right-hand side of (7.6) and taking the expectation gives $\mathrm V\big(\boldsymbol v^{(b)}_{t+h|t}\big)+\mathrm V\big(\boldsymbol v^{(a)}_{t+h|t}\big)-\frac2n\mathrm E\big(\boldsymbol v^{(a)\prime}_{t+h|t}\boldsymbol v^{(b)}_{t+h|t}\big)$ by the definition of the estimation variance (TM9). By (7.1), the last expectation divided by $n$ is $c^{(ab)}$ times the square root of the product of the two variances. The two sides of (7.6) are therefore equal, and the right-hand side is the expectation of a sum of squares, so it is not negative. $\square$
