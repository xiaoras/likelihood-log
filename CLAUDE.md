# The Likelihood Log — CLAUDE.md

## Project Overview
Technical blog at [likelihood-log.com](https://likelihood-log.com) by Andrea — physicist turned data scientist and quant.
Topics: mathematics & statistics, machine learning, quantitative finance, energy markets, applied economics.
Purpose: learn/review cool topics + build personal brand as an expert in data science and quantitative finance.

## Tech Stack
- **Framework**: Quarto 1.7+ (`.ipynb` and `.qmd` posts)
- **Language**: Python (numpy, pandas, scipy, plotly, statsmodels, matplotlib)
- **Output dir**: `docs/` (configured in `_quarto.yml`)
- **Deployment**: GitHub Pages from `docs/` folder, custom domain via CNAME
- **Repo**: `github.com/xiaoras/likelihood-log` (public)
- **Visualizations**: Plotly for interactive charts, matplotlib only for ACF/PACF or static diagnostics

## Repo Structure
```
├── _quarto.yml          # site config
├── index.qmd            # home/listing page
├── about.qmd            # about page
├── posts/               # source posts (.ipynb)
│   ├── _metadata.yml
│   ├── data/            # datasets for posts
│   └── likelihood-1.ipynb
├── _posts_drafts/       # unpublished drafts
├── _freeze/             # Quarto freeze cache
├── docs/                # rendered site (GitHub Pages serves this)
├── profile.png
├── styles.css
└── requirements.txt
```

## Writing Style

Andrea's style (distilled from Post 1):

1. **Structure**: Theory section first (brief, clean justification) → Example (build the thing with code) → Application (real-world, impactful). No fluff.
2. **Math**: Rigorous notation (LaTeX), state results clearly, but NO proofs. Focus on "what it means" and "how to use it."
3. **Code**: Python, clean and minimal. Use scipy.optimize, statsmodels, etc. Code should be self-contained within the post.
4. **Tone**: Direct, confident, slightly academic but accessible. First person sparingly. No hedging or filler.
5. **Plots**: Plotly for interactive plots. Keep them simple and purposeful.
6. **Length**: ~1500 words of prose + code + math. Posts should be digestible in one sitting.
7. **Connecting thread**: Each post ties back to likelihood/MLE where possible — it's the blog's identity.
8. **Examples**: 1-2 impactful examples per post, relevant to finance/business. NVDA stock data is the running example in Thread 1.

## Published Posts

| # | Title | Date | File | Categories | Summary |
|---|-------|------|------|------------|---------|
| 1 | Likelihood and the Probabilistic Origin of Loss Functions | 2025-07-01 | `posts/likelihood-1.ipynb` | math | MLE derivation of MSE and cross-entropy loss; binary classification MLE example; GBM model for stock prices with MLE parameter estimation and simulation |

## Editorial Calendar — Topic Backlog

### Thread 1: From GBM to Time Series Models (quant core)
Each post generalizes the previous model, with MLE estimation and the same NVDA dataset.

| # | Topic | Key ideas | Builds on |
|---|-------|-----------|-----------|
| 2 | **Ornstein-Uhlenbeck & Mean Reversion** | OU process SDE, exact solution, connection to AR(1), MLE for OU params. Example: mean-reverting spread or commodity | Post 1 (GBM) |
| 3 | **AR(p) → ARIMA** | Generalizing memory beyond AR(1), differencing, integration, model selection (AIC/BIC — ties to likelihood!). Example: macro series | Post 2 |
| 4 | **GARCH — Modelling Volatility** | Heteroscedasticity, ARCH → GARCH, MLE for GARCH params, combining with ARIMA. Example: VIX or NVDA vol clustering | Post 3 |

### Thread 2: Hidden Structure & Regimes
Markov models and latent states — directly relevant to regime detection in markets.

| # | Topic | Key ideas | Builds on |
|---|-------|-----------|-----------|
| 5 | **Markov Chains** | Transition matrices, stationary distribution, ergodicity. Example: credit rating migrations or market regimes | Standalone (light prereq: linear algebra) |
| 6 | **Hidden Markov Models** | Hidden regimes, forward-backward, Baum-Welch (EM = MLE!), Viterbi. Example: bull/bear regime detection on NVDA | Post 5 |

### Thread 3: Jumps & Fat Tails
Why Gaussian models fail and how to fix them.

| # | Topic | Key ideas | Builds on |
|---|-------|-----------|-----------|
| 7 | **Poisson Processes → Merton Jump-Diffusion** | Poisson process basics, compound Poisson, Merton's model (GBM + jumps), MLE or method of moments. Example: earnings surprise jumps | Post 1 (GBM) |

### Thread 4: Bayesian Inference (planned expansion)
Natural continuation of the "Likelihood Log" brand — from MLE to full posterior inference.

| # | Topic | Key ideas | Builds on |
|---|-------|-----------|-----------|
| 8 | **From MLE to Bayes** | Prior × Likelihood = Posterior, conjugate priors, MAP vs MLE, credible intervals. Example: estimating a conversion rate | Post 1 (MLE) |
| 9 | **MCMC & Practical Bayesian Computation** | Metropolis-Hastings, PyMC/Stan, diagnostics. Example: Bayesian linear regression on a financial dataset | Post 8 |

### Thread 5: Modern ML for Time Series (planned expansion)
Bridging classical models with modern approaches.

| # | Topic | Key ideas | Builds on |
|---|-------|-----------|-----------|
| 10 | **Gradient Boosting for Time Series** | Feature engineering from lags, XGBoost/LightGBM, cross-validation for time series, comparison with ARIMA | Posts 3-4 |
| 11 | **Sequence Models: RNNs, LSTMs, Transformers** | Why sequential structure matters, attention for time series, practical comparison. When classical > neural and vice versa | Post 10 |

### Thread 6: Energy Markets & Applied Economics (planned expansion)
Differentiated content leveraging Andrea's industry background.

| # | Topic | Key ideas | Builds on |
|---|-------|-----------|-----------|
| 12 | **Mean Reversion in Commodity Prices** | OU applied to gas/power spot prices, seasonal decomposition, storage-driven dynamics | Post 2 (OU) |
| 13 | **Regime Switching in Energy Markets** | HMM applied to energy prices: high/low volatility regimes, renewable intermittency effects | Post 6 (HMM) |

### Thread 7: Portfolio Optimization & Hedging (future)
Theory and practice of optimal allocation, with real energy market examples.

| # | Topic | Key ideas | Builds on |
|---|-------|-----------|-----------|
| 14 | **Mean-Variance Optimization & Beyond** | Markowitz, efficient frontier, Black-Litterman, practical pitfalls (estimation error). Example: multi-asset portfolio | Standalone |
| 15 | **Hedging with Shape Contracts** | Energy-specific: base/peak/shape products, hedging a BESS (battery storage), optimal hedge ratios via regression | Post 14, Thread 6 |

### Thread 8: Reinforcement Learning (future)
Learning from scratch — from bandits to policy optimization.

| # | Topic | Key ideas | Builds on |
|---|-------|-----------|-----------|
| 16 | **Bandits & MDPs** | Explore/exploit, Bellman equation, value iteration. Example: dynamic pricing or ad placement | Standalone |
| 17 | **Q-Learning → Deep RL** | Tabular Q-learning, function approximation, DQN. Example: simple trading agent or inventory management | Post 16 |

### Thread 9: Mathematical Macroeconomics (future)
Formal models behind macro policy — learning the math from a quant perspective.

| # | Topic | Key ideas | Builds on |
|---|-------|-----------|-----------|
| 18 | **IS-LM and the Solow Model** | Equilibrium macro models, steady states, comparative statics. Example: simulate policy shocks | Standalone |
| 19 | **DSGE Models** | Dynamic stochastic general equilibrium, linearization, Euler equations, calibration vs estimation. Example: replicate a simple DSGE from a paper | Post 18 |

### Suggested Publication Order (interleaved for variety)
1. ✅ Post 1: Likelihood + GBM (published)
2. Post 2: OU & Mean Reversion (Thread 1)
3. Post 5: Markov Chains (Thread 2)
4. Post 8: From MLE to Bayes (Thread 4)
5. Post 3: AR(p) → ARIMA (Thread 1)
6. Post 7: Poisson → Jump-Diffusion (Thread 3)
7. Post 6: HMMs (Thread 2)
8. Post 4: GARCH (Thread 1)
9. Post 9: MCMC (Thread 4)
10. Post 10: Gradient Boosting for TS (Thread 5)
11. Post 12: Mean Reversion in Commodities (Thread 6)
12. Post 11: Sequence Models (Thread 5)
13. Post 13: Regime Switching in Energy (Thread 6)

## Workflow

### Writing a new post
1. Create notebook in `posts/` (e.g., `posts/ou-process.ipynb`)
2. Add YAML front matter: title, date, categories, draft status
3. Write following the style guide above
4. Data files go in `posts/data/`
5. Render locally: `quarto render`
6. Review rendered output in `docs/`
7. When ready: set `draft: false`, commit, push → GitHub Pages deploys automatically

### Draft management
- Use `draft: true` in post YAML to keep posts out of the listing
- Alternatively, keep WIP notebooks in `_posts_drafts/`

### LinkedIn summaries
- After finalizing a post, generate a LinkedIn summary: 3-4 sentences capturing the hook, the key insight, and a call to read. Keep it punchy and non-academic.

## Analytics — Plausible

**What it is**: Privacy-friendly, cookie-free web analytics. Single-page dashboard showing page views, unique visitors, traffic sources, top pages, countries. No cookie banners needed. GDPR-compliant out of the box.

**Cost**: $9/month (Starter plan, up to 10k monthly pageviews — plenty for a new blog). 30-day free trial, no credit card required.

**Setup steps**:
1. Sign up at [plausible.io](https://plausible.io) — enter `likelihood-log.com` as your site domain
2. Plausible gives you a script tag. It looks like:
   ```html
   <script defer data-domain="likelihood-log.com" src="https://plausible.io/js/script.js"></script>
   ```
3. Create a file `plausible.html` in the repo root containing just that `<script>` tag
4. Add to `_quarto.yml` under `format: html:`:
   ```yaml
   format:
     html:
       theme: cosmo
       toc: false
       math: mathjax
       css: styles.css
       include-in-header: plausible.html
   ```
5. `quarto render`, commit, push. Done.

**Dashboard**: Visit `plausible.io/likelihood-log.com` (after login) to see all stats. Key metrics to watch:
- **Unique visitors** and **pageviews** per post (tells you which topics resonate)
- **Sources** (tells you if LinkedIn promotion is working)
- **Countries** (audience profile)

**Alternative (free)**: If $9/month feels premature for a brand-new blog, use Google Analytics instead — Quarto has built-in support:
```yaml
website:
  google-analytics: "G-XXXXXXXXXX"
```
Or use [GoatCounter](https://goatcounter.com) (free for non-commercial, similar simplicity to Plausible).

## Commands
```bash
# Render site locally
quarto render

# Preview with live reload
quarto preview

# Render single post
quarto render posts/likelihood-1.ipynb

# Deploy (just push to main — GitHub Pages serves docs/)
git add -A && git commit -m "..." && git push
```

## Important Notes
- The `.idea/` directory should be in `.gitignore` (it's currently tracked — clean up)
- `_site/` is generated but `docs/` is the actual output dir; `_site/` can be gitignored
- CNAME file must stay in `docs/` for the custom domain to work
- Keep `_freeze/` committed for reproducibility without re-executing notebooks
