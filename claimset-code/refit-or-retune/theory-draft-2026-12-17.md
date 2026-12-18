# refit-or-retune: agreed theory after the review of 2026-12-17 (working copy)

Supersedes theory-draft-2026-12-16.md for everything before Proposition 6. Agreed with Ivan in chat; not yet in the lab record.
Claimset title at export: "When to re-estimate and when to re-tune a forecasting model?" (branch stays refit-or-retune; the tool cannot rename a study).

Notation rules: Greek = true/population, Latin = estimated; hats allowed on mu, sigma, Delta. Vectors bold lower case. Model superscript (a) ALWAYS written (mu^{(a)} vs mu must stay distinct). Double superscript (ab) = a quantity involving two models, which may be the same model. No unnecessary new symbols; steps of proofs spelled out; display equations numbered.

## Block A: what happens and why

- D1 True structure. Series i=1..n, finite variance. mu_{i,t+h|t} = E(y_{i,t+h} | all information up to origin t), so y_{i,t+h} = mu_{i,t+h|t} + eta_{i,t+h|t}; eta = "error of the true structure" (one name everywhere), zero conditional expectation by construction, conditional variance sigma^2_{i,t+h|t}. Vectors y_{t+h}, mu_{t+h|t}, eta_{t+h|t}.
- D2 Point forecast and forecast error (absorbs old D3). A model (a) is a model form with its hyperparameters. Estimated on the data up to origin t, per series (local) or for all series together (global), it gives hat mu^{(a)}_{i,t+h|t}, an estimate of mu_{i,t+h|t}, with forecast error e^{(a)}_{i,t+h|t} = y_{i,t+h} - hat mu^{(a)}_{i,t+h|t}. Vectors. A double superscript (ab) marks a quantity that involves two models, (a) and (b), which may be the same model. (No "superscript omitted" rule.)
- D3 (empty, merged into D2).
- D4 MSE. MSE^{(a)}_{t+h|t} = (1/n) sum_i E((e^{(a)}_i)^2) = (1/n) E(e'e), expectation over the future values y_{i,t+h}, given the point forecasts.
- D5 Population structure of a model. mu^{(a)}_{i,t+h|t} = E(hat mu^{(a)}_{i,t+h|t} | t), over the uncertainty of its estimated parameters and any randomness in its estimation (e.g. random initial weights), given all information up to t. Vector mu^{(a)}_{t+h|t}.
- D6 (cut, merged into D7).
- D7 Decomposition of the observation. y = hat mu^{(a)} [forecast] + v^{(a)} [estimation error] + xi^{(a)} [misspecification error] + eta [error of the true structure].
  - estimation error v^{(a)} = mu^{(a)} - hat mu^{(a)}: distance of this estimate from the model's population structure, due to the sample; expectation zero by D5.
  - misspecification error xi^{(a)} = mu - mu^{(a)}: distance of the population structure from the true structure; not random given information up to t; also contains any finite-sample bias of the estimator.
  - eta: D1.
  Forecast error e^{(a)} = v^{(a)} + xi^{(a)} + eta. Chatfield (1995): parameter uncertainty, model uncertainty, inherent randomness. Vectors v^{(a)}, xi^{(a)}.
- Note on Delta_o. Change between origins t-1 and t, model (a) at t-1 and model (b) at t: Delta_o xi^{(ab)}_{t+h} = xi^{(b)}_{t+h|t} - xi^{(a)}_{t+h|t-1}. Not a difference over time: the target t+h stays fixed.
- D8 Mean squared revision. Revision = Delta_o hat mu^{(ab)}_{t+h}; MSR^{(ab)}_{t+h} = (1/n) Delta_o hat mu' Delta_o hat mu. Squared measure of vertical instability (Godahewa et al. 2025), rolling-origin instability (Van Belle et al. 2023), incongruence (Pritularga & Kourentzes 2024). References to check.
- D9 Mean squared revision error. Revision error = Delta_o mu_{t+h} - Delta_o hat mu^{(ab)}_{t+h} = Delta_o xi^{(ab)} + Delta_o v^{(ab)} (by D7). MSRE^{(ab)}_{t+h} = its mean square. Zero when the errors of the forecasts do not change between the two origins.
- D10 Estimation variance and persistence. V(v^{(a)}_{t+h|t}) = (1/n) sum_i V(v^{(a)}_{i,t+h|t}) = (1/n) E(v'v) (expectation of D5). rho^{(ab)}_{t+h} = correlation, pooled across series, between v^{(a)}_{t+h|t-1} and v^{(b)}_{t+h|t}; expectation jointly over the parameter uncertainty at both origins. Near one: error carries over; near zero: new at each origin.
- D11 Updating a model. Model (a) produced the forecast at t-1. At t it can be:
  - refitted: hyperparameters and parameter estimates stay, model applied to the data up to t (fable's refit, reestimate = FALSE);
  - re-estimated (retrained, in machine-learning terms): hyperparameters stay, model estimated again on data up to t, giving hat mu^{(a)}_{t+h|t};
  - re-tuned: hyperparameters, including the model form, selected again on data up to t, possibly giving a different model (b), then estimated, giving hat mu^{(b)}_{t+h|t}.
  OPEN: no notation yet for the forecast of a refitted model (estimated earlier, applied at t); no proposition yet compares re-estimating with refitting (Q1, Q2).
- P1 Components of the MSE (absorbs old P5; known result, Hastie et al. 2009, section to check).
  (1.1) given the forecasts: MSE^{(a)} = (1/n) sum sigma^2 + (1/n)(xi+v)'(xi+v).
  (1.2) expected MSE: (1/n) sum sigma^2 [noise] + (1/n) xi'xi [misspecification] + V(v) [estimation variance].
- P2 Distance between the point forecasts of two models (law of cosines; ours is the reading). (s^{(a)})^2 = second term of (1.1).
  (2.1) (1/n)||hat mu^{(a)} - hat mu^{(b)}||^2 = (s^{(a)})^2 + (s^{(b)})^2 - 2 kappa^{(ab)} s^{(a)} s^{(b)}; kappa^{(ab)} uncentred correlation across series of the two models' errors.
  (2.2) equal MSE: 2 s^2 (1 - kappa^{(ab)}).
  Same for population structures with xi in place of xi+v. Example (truth (100,100)) and remark on Watson-Daniels et al. (2024) kept.
- Lemma 1 Components of the revision.
  (3.1) MSR^{(ab)} = (1/n) Delta_o mu' Delta_o mu + MSRE^{(ab)} - (2/n) Delta_o mu'(Delta_o xi^{(ab)} + Delta_o v^{(ab)}).
  (3.2) Delta_o xi^{(ab)} = Delta_o xi^{(aa)} + (xi^{(b)}_{t+h|t} - xi^{(a)}_{t+h|t}).
  Illustration: revision = c * Delta_o mu gives MSR = c^2 m, MSRE = (1-c)^2 m. Remark: Brazdik, Humplova, Kopriva (2015), to read.
- P4 Components of the expected MSRE.
  (4.1) E(MSRE^{(ab)}) = (1/n) Delta_o xi^{(ab)}' Delta_o xi^{(ab)} + V(v^{(b)}_{t+h|t}) + V(v^{(a)}_{t+h|t-1}) - 2 rho^{(ab)} sqrt(product).
  (4.2) equal variances: second part = 2V(1 - rho^{(ab)}).
  Remark: rho enters the expected MSRE but not the expected MSE.
- P6 (under discussion): gain in expected MSE and cost in expected MSRE of switching from (a) to (b) rather than re-estimating (a). Remark citing Hansen, Lunde, Nason (2011) for models the data cannot tell apart. Gaps: switch treated as given; stability of relative accuracy between validation window and t.

## Block B: when to re-tune (to build after P6)

- D12 Validation MSE. hat MSE^{(a)}_t = (1/n) sum_i (1/T_v) sum_{j=t-T_v-h+1}^{t-h} (e^{(a)}_{i,j+h|j})^2, model either re-estimated or only refitted at each of these origins. One common way of re-tuning: lowest validation MSE among M candidates.
- Assumption 1 (independence of per-series differences in validation MSE across series) with its remark; variance of the difference estimated by the sample variance of per-series differences / n (Neyman 1923; Imbens & Rubin 2015, to check); conservative when series differ.
- Cantelli remark: P(picking the worse of two) <= sigma^2/(sigma^2 + Delta^2); example Delta=2, sigma=1.5 -> 0.36; 5% needs Delta >= 6.5.
- Recommendation: weigh an estimated gain (difference in validation MSE, with its uncertainty; test cited, not ours: Diebold-Mariano, model confidence set) against the revision a switch would cause, part of which is computable at t.
- Ideas kept: thresholds 4.36 / 2.81 (Mercadier & Strobel 2021) / 1.64; Cochran n > 25 gamma^2.

## Cut

- D13 (model confidence set as a definition); switching-rule propositions; old D11 symbols (lambda, theta, f, x_t); symbols c^{(ab)}, omega, gamma, Omega, Gamma.

## To read before settling novelty

- Spiliotis & Petropoulos (2024, EJOR 314(1) 111-121); Zanotti (2025a, b); Watson-Daniels et al. (2024); arXiv 2606.06670 "When Should Forecasting Models Be Re-Specified?"; Brazdik et al. (2015); Nordhaus (1987).

## Research questions (draft, new terms)

- Q1 When does re-estimating a model reduce its MSE?
- Q2 When does re-estimating a model increase its MSRE?
- Q3 When does re-tuning reduce the MSE more than re-estimating?
- Q4 When does re-tuning increase the MSRE more than re-estimating?

## Proposition 6 and corollaries (agreed 2026-12-17, after the review)

- P6 Gain and cost of re-tuning. Model (a) produced the forecast at t-1; (b) a given model, not selected from the data. Re-tuning (switch to (b)) versus re-estimating (a), at origin t.
  (6.1) change in expected MSE = [(1/n) xi^{(b)}'xi^{(b)} - (1/n) xi^{(a)}'xi^{(a)}] (difference in misspecification) + [V(v^{(b)}_{t+h|t}) - V(v^{(a)}_{t+h|t})] (difference in estimation variance).
  (6.2) change in expected MSRE, first part = (1/n)(xi^{(b)}_t - xi^{(a)}_t)'(xi^{(b)}_t - xi^{(a)}_t) [gap between the two models] + (2/n) Delta_o xi^{(aa)}'(xi^{(b)}_t - xi^{(a)}_t) [interaction with the new information].
  (6.3) second part (estimation) = V(v^{(b)}_t) - V(v^{(a)}_t) - 2 sqrt(V(v^{(a)}_{t-1})) (rho^{(ab)} sqrt(V(v^{(b)}_t)) - rho^{(aa)} sqrt(V(v^{(a)}_t))).
  Part 3: gap G >= 0, zero only if same misspecification errors; interaction either sign; gap + interaction > 0 whenever G > 4A, A = (1/n) Delta_o xi^{(aa)}' Delta_o xi^{(aa)} (Cauchy-Schwarz: G - 2 sqrt(AG)).
  Proof: (1.2) for each model; (4.1) for (aa) and (ab); (3.2); subtraction.
- C6.1 Equal estimation variances (all three = V): (6.1) = difference in misspecification alone; (6.3) = 2V(rho^{(aa)} - rho^{(ab)}) (6.4).
  Reading: re-estimating contributes 2V(1 - rho^{(aa)}) (near zero when rho^{(aa)} near one); switching contributes 2V(1 - rho^{(ab)}) (2V if errors unrelated): twice what estimation variance adds to the expected MSE. Large for models estimated on little data, small for models estimated on a lot. rho values argued, not proved: for simulations.
- C6.2 Equal variances and equal persistence: (6.3) = 0; change in expected MSRE = (6.2) alone.
  Reading: most favourable case for re-tuning on the estimation side; even then the gap remains; positive when G > 4A (stable conditions); interaction can offset only after a large change in model (a)'s own misspecification error (a break). Bound for Block B: E[(1/n)||hat mu^{(a)}_t - hat mu^{(b)}_t||^2] = G + (1/n) E||v^{(b)}_t - v^{(a)}_t||^2 >= G (computable at t; to state and prove in Block B).
- C6.3 No change in model (a)'s misspecification error (Delta_o xi^{(aa)} = 0, i.e. Delta_o mu = Delta_o mu^{(aa)}): interaction zero; change = gap + (6.3).
  Reading: nothing can offset the gap; re-estimating has no misspecification part in (4.1); with C6.2 the change is exactly the gap; if (a) is correctly specified the gap equals the first part of (6.1) (same amount added to expected MSE and expected MSRE). Sign of total still depends on (6.3).
- C6.4 Same misspecification errors (xi^{(b)}_t = xi^{(a)}_t): (6.2) = 0; change in expected MSE = difference in estimation variance; change in expected MSRE = (6.3).
  Reading: same model on average (e.g. number of trees in a random forest); with rho^{(aa)} near one, rho^{(ab)} = 0 and equal variances of (a) at both origins, (6.3) is about V(v^{(b)}) + V(v^{(a)}): gain is a difference of variances, cost their sum. General point: the revision cost is paid once at the switch, the change in expected MSE is earned at every later origin (needs a result on the origins after the switch; Block B).
- C6.5 Equally accurate models with equal estimation variances: (6.1) = 0; gap = (2/n) xi^{(a)}'xi^{(a)} (1 - kappa^{(ab)}) (6.5), kappa^{(ab)} of the misspecification errors.
  Reading: models the data cannot tell apart (Hansen, Lunde, Nason 2011; Watson-Daniels et al. 2024); cost = how wrong x how differently wrong; with kappa = 0, unrelated estimation errors, rho^{(aa)} near one and C6.3, a switch adds (2/n) xi'xi + 2V = twice the reducible part of the expected MSE, for no accuracy. Idea for Block B: search near the current setting (kappa high).
- The "what it means" readings are interpretive claims, separate from the formal ones; not yet in the lab draft.
- Open in Block A: Q1/Q2 (re-estimating vs refitting; notation for a refitted model); expected MSRE at the origins after a switch.

## Added after Proposition 6 (agreed 2026-12-17)

- Definition (number open): estimation error that averages over observations. m_t = number of observations at origin t, m_t = m_{t-1} + 1. v^{(a)}_{t+h|t} = (1/m_t) sum_{j=1}^{m_t} v^{(a)}_{j,t+h}; v^{(a)}_{j,t+h} (bold, no "|t") = contribution of observation j to the estimation errors of the n series for target t+h. Contributions do not depend on the origin, have expectation zero; for two such models, contributions of different observations are uncorrelated and (1/n)E(v^{(a)}_j' v^{(b)}_j) is the same for every j. Exact for the sample mean; first order for least squares, ML, estimators with an influence-function representation (van der Vaart 1998, to check) with independent observations; not for single trees or random elements in estimation.
- Lemma 2 A switch and the distance between two forecasts (exact, no expectation, no condition). Place before P6.
  (L2.1) MSRE^{(ab)} = MSRE^{(aa)} + (1/n)||hat mu^{(a)}_t - hat mu^{(b)}_t||^2 + (2/n)(Delta_o mu - Delta_o hat mu^{(aa)})'(hat mu^{(a)}_t - hat mu^{(b)}_t).
  (L2.2) MSR^{(ab)} = MSR^{(aa)} + (1/n)||hat mu^{(a)}_t - hat mu^{(b)}_t||^2 - (2/n) Delta_o hat mu^{(aa)}'(hat mu^{(a)}_t - hat mu^{(b)}_t). Every term computable at t.
  Proof: (L2.3) Delta_o hat mu^{(ab)} = Delta_o hat mu^{(aa)} - (hat mu^{(a)}_t - hat mu^{(b)}_t); square. P6 is the expectation of (L2.1); its proof can be shortened from Lemma 2 (statement unchanged).
- P7 Persistence under re-estimating and re-tuning. For models (a), (b) whose estimation errors average over observations; c^{(ab)} (7.2) = correlation pooled across series between v^{(a)}_{t+h|t} and v^{(b)}_{t+h|t}.
  (1) V(v^{(a)}_{t-1}) = (m_t/m_{t-1}) V(v^{(a)}_t); (2) rho^{(aa)} = sqrt(m_{t-1}/m_t) (7.3); (3) rho^{(ab)} = sqrt(m_{t-1}/m_t) c^{(ab)} <= rho^{(aa)} (7.4).
  Proof via q^{(ab)} = (1/n)E(v_j^{(a)}' v_j^{(b)}) (local), (7.5): cross moment of averages over k and l >= k observations = q^{(ab)}/l.
- C7.1 Estimation part of the cost of a switch. Under re-estimating the estimation part of (4.1) is V(v^{(a)}_t)/m_{t-1}; re-tuning changes it by (7.6) V(v^{(b)}_t) + V(v^{(a)}_t) - 2 c^{(ab)} sqrt(V V) = (1/n)E||v^{(b)}_t - v^{(a)}_t||^2 >= 0. Equal variances: 2V(1 - c^{(ab)}) (replaces "2V" in the readings of C6.1, C6.4, C6.5).
- Condition 3 (small change in model (a)'s misspecification error) is not a theorem: it stays the condition of C6.3; exact in two cases (no dynamics, inputs known in advance; model responds to news as the true structure does). Nordhaus (1987) for revisions of the true structure.
- Clarifications ("what it means") agreed for P1, P2, Lemma 1, P4, P6, P7, C7.1, Lemma 2, C6.1-C6.5: go into claim summaries; the argued parts become interpretive claims with argument support (second draft, after the proofs have verdicts), resting only on what a recommendation uses.

## Decision 2026-12-17 15:31 (Ivan: "Yes to (1)")

The equal cases become corollaries at the claim level: Corollary 2.1 = equation (2.2) (same MSE), depends on Proposition 2; Corollary 4.1 = equation (4.2) (equal estimation variances), depends on Proposition 4. In the lab H3 and H6 stay single statements holding both; evidence per claim: (2.2) from RN4, (4.2) from RN8.2, (4.1) from RN8.1. Proof files restructured accordingly, no change to the mathematics.

## Decision 2026-12-17 15:47 (Ivan: "Confirmed and agreed, and approved")

Corollary 6.5 keeps its remark: kappa^{(ab)} is defined when xi^{(a)}'xi^{(a)} > 0; if it is zero both models are correctly specified at origin t and the gap is zero. In the claimset Corollary 6.5 depends on Corollary 2.1 (population structures). Proposition 6 was proved through (4.1) and (3.2), not through Lemma 2.

## Decision 2026-12-17 15:52 (Ivan: "The equations should be numbered sequentially.")

Proposition 7 renumbered in order of appearance: (7.1) c^{(ab)} (was 7.2); (7.2) V(v^{(a)}_{t-1}) = (m_t/m_{t-1}) V(v^{(a)}_t) (was unnumbered, then 7.1); (7.3) to (7.6) unchanged. The results of runs RN15 and RN16 use the earlier numbers: their "equation (7.1)" is now (7.2).

## Q1 and Q2: re-estimating against refitting (started 2026-12-17 17:00)

- All eight plans decided 15:53; H1-H18 supported with Ivan's checks CK1-CK18.
- Definition (point forecast of a refitted model), agreed 17:44 ("Yes. Let's do it, one at a time."): tilde mu^{(a)}_{t+h|t} = point forecasts of model (a) from the information up to origin t with the parameter estimates of origin t-k, k >= 1 (k not shown in the notation). Errors tilde xi^{(a)}_{t+h|t} (not random) and tilde v^{(a)}_{t+h|t} (expectation zero over parameter uncertainty): y = tilde mu + tilde v + tilde xi + eta. Tilde on a Greek mu replaces the hat; no symbol for the population structure of the refitted model.
- Plan of results (Ivan agreed): (1) general proposition for Q1 and Q2, letting both errors differ; (2) corollaries: same population structure (tilde xi = xi_{t+h|t}); estimation error carried over (tilde v = v_{t+h|t-k}), which is Ivan's simple form y = tilde mu + v_{t+h|t-1} + xi_{t+h|t} + eta; (3) with Proposition 7: age-k estimates cost (k/m_{t-k}) V(v_t) in expected MSE, no estimation part in expected MSRE under refitting. Candidate theory behind Spiliotis & Petropoulos (2024), paper not yet read: conjecture.
- Ivan's reason for the general form: assuming both special cases "closes the potentially useful propositions on when to re-estimate".

## Agreed 2026-12-18 (Q1/Q2 and the revision of Proposition 7)

- Proposition 8 part 1 agreed ("Looks good"): re-estimating changes the expected MSE by (8.1) = [(1/n) xi_t'xi_t - (1/n) tilde xi_t' tilde xi_t] + [V(v_t) - V(tilde v_t)]. Proof: (1.2) applies to the refitted forecast (same form of decomposition); subtract. Reading: two reasons to re-estimate (the structure the estimates converge to has moved; more data lowers the variance).
- Notation: sample at origin t = observations 1..t, so m_t is replaced by t everywhere (Ivan). No contributions with double time indices (Ivan: the clash comes from double time indices; v_j is not an in-sample error).
- Refitting, variance property (agreed in principle): at a given origin and horizon, estimation variance with parameters estimated on the first t-k observations is (t/(t-k)) V(v_{t+h|t}); bound: gain from the variance term / expected MSE <= k/(t-k). Not yet proved or recorded.
- Rule for when to re-estimate (sketch, Ivan: "very good and useful"): trigger 1 age, k/(t-k) above the tolerated share of MSE; trigger 2 movement, refitted model's MSE since the last estimation above its validation MSE at that estimation (same horizon; needs noise and misspecification stable across origins; repeated checking). Not ours: Giacomini & Rossi (2009, REStud 76(2) 669-705, forecast breakdowns); Chu, Stinchcombe & White (1996, Econometrica 64(5) 1045-1065, monitoring); drift-triggered retraining (arXiv 2510.10320). Abstracts only. Ours: the reference level and the bound. Ladder: refit, re-estimate when errors drift, re-tune when re-estimating does not restore the level.
- Definition (estimation error that updates with each observation), replaces the averaging definition (TM11): (1) V(v_{t+h|t}) = ((t-1)/t) V(tilde v_{t+h|t}); (2) v_{t+h|t} - ((t-1)/t) tilde v_{t+h|t} has expectation zero and is uncorrelated, pooled across series, with the estimation error at origin t-1 of any such model. Exact: sample mean, least squares with inputs known in advance. First order: LS/ML for models whose one-step errors are uncorrelated (ETS, ARIMA); reference needed. Fails: random elements in training; non-smooth estimation (trees).
- Proposition 7 (revised, agreed "Great! Next"): tilde rho^{(ab)}_{t+h} (7.1) = correlation pooled across series between v^{(a)}_{t+h|t-1} and tilde v^{(b)}_{t+h|t} (persistence under refitting); rho^{(ab)}_{t+h} = sqrt((t-1)/t) tilde rho^{(ab)}_{t+h} (7.2). Proof: split v^{(b)}_t by condition 2 (numerator), condition 1 (denominator), divide.
- Corollary 7.1 (revised): models in which the new observation carries no information about the target: if refitting does not change the forecast, tilde mu^{(a)}_{t+h|t} = hat mu^{(a)}_{t+h|t-1} (so tilde v_t = v_{t-1}), and likewise for (b), then rho^{(aa)} = sqrt((t-1)/t), rho^{(ab)} <= rho^{(aa)} (7.3). The proved H17 is this corollary with m_t for t. General inequality rho^{(ab)} <= rho^{(aa)} dropped; c^{(ab)} dropped from the statement.
- Reading (agreed wording, general terms, no "regressors"): re-estimating costs sqrt((t-1)/t) (new observation moves the estimates) and tilde rho^{(aa)} (new observation is information about the target; same estimates give a different forecast); refitting pays the second only. Depends on whether the model treats its forecast errors for different steps ahead as correlated, not on stats vs ML; ETS(A,N,N) with alpha = 0 vs alpha > 0.
- Open: old Corollary 7.1 (estimation part of the cost of a switch) to restate with part 2 of Proposition 8; novelty of (7.2) not searched; first-order claim needs a reference; Zanotti: less frequent retraining often improves stability (consistent with random training elements).
