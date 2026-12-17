# refit-or-retune: agreed theory so far (working copy, 2026-12-16)

Status: agreed with Ivan in chat, not yet in the lab record. Kept here so nothing is lost while the literature check runs.
Notation rules: Greek = true/population, Latin = estimated; hats allowed on mu, sigma, theta, lambda, Delta. Vectors bold lower case, matrices bold capitals. Model index in brackets: (a), (b).

## Definitions

- D1 True structure. Series i=1..n, finite variance y_{i,t}. mu_{i,t+h|t} = E(y_{i,t+h} | information up to t). eta_{i,t+h|t} = y_{i,t+h} - mu_{i,t+h|t}, zero conditional mean by construction, variance sigma^2_{i,t+h|t}. Vectors y_{t+h}, mu_{t+h|t}, eta_{t+h|t}; y = mu + eta. No further assumption.
- D2 Point forecast. hat mu^{(a)}_{i,t+h|t}: estimate of mu produced at origin t by model (a) from data up to t (local or global). Vector hat mu^{(a)}_{t+h|t}.
- D3 Forecast error. e^{(a)}_{i,t+h|t} = y_{i,t+h} - hat mu^{(a)}_{i,t+h|t}; includes the error of estimating the structure. (e_t = e_{t|t-1}.)
- D4 MSE. MSE_{t+h|t} = (1/n) sum_i E(e_{i,t+h|t}^2) = (1/n) E(e'e); expectation conditional on information up to t (forecasts fixed), taken per series, then averaged.
- D5 Structure of a model. mu^{(a)}_{t+h|t} = E(hat mu^{(a)}_{t+h|t} | t): expectation over the uncertainty of the estimated parameters (and any randomness of the procedure, e.g. initial weights), given all information up to t. Equals mu for the true model (up to finite-sample bias). Superscript omitted when only one model is involved.
- D6 Misspecification error. xi^{(a)}_{t+h|t} = mu_{t+h|t} - mu^{(a)}_{t+h|t}; also contains any finite-sample bias of the estimator.
- D7 Decomposition of the observation and estimation error.
  y_{t+h} = hat mu^{(a)} (forecast) + v^{(a)} (estimation error) + xi^{(a)} (misspecification error) + eta (error of the true structure);
  hat mu^{(a)} + v^{(a)} = mu^{(a)} population structure of model (a); mu^{(a)} + xi^{(a)} = mu population structure of the true model.
  v: zero expectation given information up to t; xi: fixed given t; eta: zero expectation given t.
  e^{(a)} = v^{(a)} + xi^{(a)} + eta. Chatfield (1995): eta = inherent randomness, v = parameter uncertainty, xi = model uncertainty.
- Note (before D8). Delta_o: change between origins t-1 and t for the same target, for the model used at each origin: Delta_o xi_{t+h} = xi_{t+h|t} - xi_{t+h|t-1}. Not a difference over time.
- D8 Revision. REV_{t+h} = (1/n) Delta_o hat mu_{t+h}' Delta_o hat mu_{t+h}. Squared measure of vertical instability (Godahewa et al. 2025), rolling-origin instability (Van Belle et al. 2023), incongruence (Pritularga & Kourentzes 2024). DOIs to check.
- D9 Excess revision. EREV_{t+h} = (1/n)(Delta_o xi + Delta_o v)'(Delta_o xi + Delta_o v). Zero for a forecaster that always gives the true structure.
- D10 Estimation variance and persistence. V(v_{t+h|t}) = (1/n) E(v'v). rho_{t+h}: correlation between estimation errors at origins t-1 and t, pooled across series; rho^{(ab)} for model (a) at t-1 and (b) at t; refitting = rho^{(aa)}.
- D11 Hyperparameters and fitted forecasting function. lambda hyperparameters (model form, depth, learning rate); hat lambda_t selected on data up to t; hat f_t(.; lambda) fitted function; hat mu_{t+h|t} = hat f_t(x_t; lambda); parametric: hat theta_t(lambda). Keep = hat f_s(x_t; hat lambda_s); refit = hat f_t(x_t; hat lambda_s); re-tune = hat f_t(x_t; hat lambda_t). Model form choice (e.g. by AIC) counts as lambda.
- D12 Validation MSE. hat MSE^{(a)}_t = (1/n) sum_i (1/T_v) sum_{j=t-T_v-h+1}^{t-h} (e^{(a)}_{i,j+h|j})^2. Selection = lowest validation MSE among M candidates.

## Propositions (agreed)

- P1 MSE = (1/n) sum sigma^2 + (1/n) sum (xi + v)^2. Conditional form of the usual decomposition (Hastie et al. 2009, check section).
- P2 Distance between two forecasts: c^{(ab)} = hat mu^{(a)} - hat mu^{(b)} = (xi^{(b)} - xi^{(a)}) + (v^{(b)} - v^{(a)}); (1/n) c'c = s_a^2 + s_b^2 - 2 kappa_ab s_a s_b, kappa uncentred correlation of (xi+v) across series; equal MSE -> 2 s^2 (1 - kappa). Example: truth (100,100); A (110,100), B (100,110): kappa 0, distance 100; C (90,100): kappa -1, distance 200.
- P3 REV = (1/n) Delta_o mu' Delta_o mu + EREV - (2/n) Delta_o mu'(Delta_o xi + Delta_o v). Illustration: forecasts move by c * Delta_o mu -> REV = c^2 (1/n) Delta_o mu' Delta_o mu (under/over-reaction). TO REVISIT: general form with model (a) at t-1, (b) at t; switching term mu^{(a)} - mu^{(b)}.
- P4 E(EREV) = (1/n) Delta_o xi' Delta_o xi + V_t + V_{t-1} - 2 rho sqrt(V_t V_{t-1}); equal variances -> 2V(1-rho). TO REVISIT with (a)/(b).
- P5 E(MSE) = (1/n) sum sigma^2 + (1/n) xi'xi + V(v). rho does not appear.
- P6 Selection error between two models: hat Delta^{(ab)}_{MSE,t} = hat MSE^{(a)} - hat MSE^{(b)}, expectation Delta_{MSE,t} (>0: (b) better), variance sigma^2_{Delta,t}. Cantelli: P(hat Delta < 0) <= sigma^2/(sigma^2 + Delta^2); prob >= 1-delta of picking the better if Delta/sigma >= sqrt((1-delta)/delta). Proof via Cantelli (1928; Grimmett & Stirzaker 2001), vocalised steps. Example: MSE ~100, Delta=2, sigma=1.5 -> up to 0.36; 5% needs Delta >= 6.5. Remark: Cantelli attained only by a two-point distribution; other shapes give smaller thresholds. MSE differences not normal; ratio would be F only with independence (violated); Pitman-Morgan reference point.

## Assumption and estimator (agreed, to be cited not proved)

- Per-series difference hat Delta^{(ab)}_{MSE,i,t} = (1/T_v) sum_j [(e^{(a)})^2 - (e^{(b)})^2], expectation Delta_{MSE,i,t}.
- Assumption 1: independence across series (finite variances). Remark: within-series serial dependence and overlap of h-step errors need no assumption (inside each difference); correlation of (a) and (b) errors on the same series cancels in the pairing; fails under common shocks (holidays, weather, menus); alternative: cluster by time / two-way.
- sigma^2_{Delta,t} estimated by sample variance of per-series differences / n (variance of a mean); unbiased if equal expected differences, conservative otherwise (Neyman 1923; Imbens & Rubin 2015, check). Remark: relative overestimation does not vanish with n.

## Dropped / on hold

- Switching-rule propositions (Cantelli 4.36, one-sided Vysochanskii-Petunin 2.81 [Mercadier & Strobel 2021, EJOR 295(1) 374-377], normal 1.64): these are tests of equal predictive accuracy (Diebold-Mariano; Model Confidence Set) - not ours. Sample-size remarks (Cochran's n > 25 gamma^2, near-ties symmetric heavy-tailed) kept as ideas.

## Research questions (draft)

- Q1 Under what conditions does refitting reduce MSE?
- Q2 Under what conditions does refitting increase EREV?
- Q3 Under what conditions does re-tuning reduce MSE more than refitting?
- Q4 Under what conditions does re-tuning increase EREV more than refitting?
