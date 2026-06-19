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
├── posts/               # source posts (.qmd / .ipynb)
│   ├── _metadata.yml
│   ├── data/            # datasets for posts
│   ├── likelihood.qmd
│   ├── ou-ar1.qmd
│   ├── nk-model.ipynb   # also has .qmd
│   └── schwartz-smith.qmd
├── scripts/             # data-generation scripts (named to match their post)
│   ├── likelihood.py
│   ├── ou-ar1.py
│   └── nk-model.py
├── _posts_drafts/       # unpublished drafts
├── _freeze/             # Quarto freeze cache
├── docs/                # rendered site (GitHub Pages serves this)
├── _site/               # Quarto intermediate output (gitignored)
├── .venv/               # Python virtual environment
├── plausible.html       # analytics script (included in header)
├── CNAME                # custom domain config
├── profile.png
├── styles.css
└── requirements.txt
```

## Writing Style

Andrea's style (distilled from Post 1):

1. **Structure**: Theory section first (brief, clean justification) → Example (build the thing with code) → Application (real-world, impactful). No fluff. This is not a structure that must be followed at all costs, bue merely a guidance to provide a template when it makes sense.
2. **Math**: Rigorous notation (LaTeX), state results clearly, but NO proofs. Focus on "what it means" and "how to use it."
3. **Code**: Python, clean and minimal. Use scipy.optimize, statsmodels, etc. Code should be self-contained within the post.
4. **Tone**: Direct, confident, slightly academic but accessible. First person sparingly. No hedging or filler.
5. **Plots**: Plotly for interactive plots. Keep them simple and purposeful.
6. **Length**: Depends on the topic, but a good guidance is ~1500 words of prose + code + math. The most important thing is that posts should be digestible in one sitting.
7. **Examples**: 1-2 impactful examples per post, relevant to finance/business. Strive to use real-world data.

## Post Status Tracker

Statuses: `published` | `ready` (draft=true, reviewed & approved, waiting to be published) | `wip` (draft=true, still being written/reviewed)

| # | Title | Status | File | Date |
|---|-------|--------|------|------|
| 1 | Likelihood and the Probabilistic Origin of Loss Functions | ready | `posts/likelihood.qmd` | - |
| 2 | Mean Reversion and the AR(1) Process | wip | `posts/ou-ar1.qmd` | - |
| 3 | The 3-Equation New Keynesian Model | wip | `posts/nk-model.qmd` | - |
| 4 | The Schwartz-Smith Two-Factor Model for Commodity Prices | wip | `posts/schwartz-smith.qmd` | - |

> **Convention**: When creating a new post, always set `draft: true`. Update this table as posts move through the pipeline.
> To publish a ready post: flip `draft: true` → `draft: false` in the notebook YAML, set the desired publication date, `quarto render`, commit, push. Then update this table.

## Editorial Calendar — Topic Backlog

Each post lists only its direct dependencies (by filename). Transitive dependencies are implicit.

| File | Title | Key ideas | Depends on |
|------|-------|-----------|------------|
| `likelihood` | Likelihood and the Probabilistic Origin of Loss Functions | Likelihood, MLE, GBM, loss functions from probability. Example: NVDA stock | — |
| `ou-ar1` | Mean Reversion and the AR(1) Process | OU process SDE, exact solution, connection to AR(1), MLE for OU params | `likelihood` |
| `nk-model` | The 3-Equation New Keynesian Model | IS curve, Phillips curve, Taylor rule, linearization, impulse responses | — |
| `schwartz-smith` | The Schwartz-Smith Two-Factor Model | Physical vs risk-neutral measure, incomplete markets, Kalman filter + MLE, forward curve fitting. Example: copper futures | `ou-ar1` |
| `arima` | AR(p) and ARIMA | Generalizing memory beyond AR(1), differencing, integration, model selection (AIC/BIC — ties to likelihood!) | `ou-ar1` |
| `garch` | GARCH — Modelling Volatility | Heteroscedasticity, ARCH → GARCH, MLE for GARCH params, combining with ARIMA. Example: VIX or NVDA vol clustering | `arima` |
| `markov-chains` | Markov Chains | Transition matrices, stationary distribution, ergodicity. Example: credit rating migrations or market regimes | — |
| `hmm` | Hidden Markov Models | Hidden regimes, forward-backward, Baum-Welch (EM = MLE!), Viterbi. Example: bull/bear regime detection on NVDA | `markov-chains` |
| `fat-tails` | Fat Tails in Financial Returns | QQ plots, excess kurtosis, Jarque-Bera test, Student-t MLE. Example: NVDA + energy spot prices | `likelihood` |
| `jump-diffusion` | Poisson Processes and Merton Jump-Diffusion | Compound Poisson, Merton's model (GBM + jumps), heavy tails vs discrete jumps | `fat-tails` |
| `mle-to-bayes` | From MLE to Bayes | Prior × Likelihood = Posterior, conjugate priors, MAP vs MLE, credible intervals | `likelihood` |
| `mcmc` | MCMC and Practical Bayesian Computation | Metropolis-Hastings, PyMC/Stan, diagnostics. Example: Bayesian linear regression | `mle-to-bayes` |
| `commodity-mean-reversion` | Mean Reversion in Commodity Prices | OU applied to gas/power spot prices, seasonal decomposition, storage-driven dynamics | `ou-ar1` |
| `energy-regimes` | Regime Switching in Energy Markets | HMM applied to energy prices: high/low volatility regimes, renewable intermittency | `hmm` |
| `mean-variance` | Mean-Variance Optimization and Beyond | Markowitz, efficient frontier, Black-Litterman, estimation error pitfalls | — |
| `shape-hedging` | Hedging with Shape Contracts | Base/peak/shape products, hedging a BESS, optimal hedge ratios via regression | `mean-variance`, `commodity-mean-reversion` |
| `is-lm-solow` | IS-LM and the Solow Model | Equilibrium macro models, steady states, comparative statics | — |
| `dsge` | DSGE Models | Linearization, Euler equations, calibration vs estimation | `is-lm-solow` |
| `var-cvar` | VaR, CVaR, and Coherent Risk Measures | Parametric VaR, historical simulation, Monte Carlo VaR, Expected Shortfall | `likelihood`, `garch`, `fat-tails` |


## Workflow

### Writing a new post
1. Create notebook in `posts/` (e.g., `posts/ou-process.ipynb`)
2. Add YAML front matter: title, date, `draft: true`
3. Write following the style guide above
4. Data files go in `posts/data/`
5. Render locally: `quarto render`
6. Review rendered output in `docs/`
7. When approved, update Post Status Tracker to `ready`
8. When it's time to publish: set `draft: false`, set the publication date, `quarto render`, commit, push, update tracker to `published`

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

## Quarto Profiles (Draft Visibility)

The site uses Quarto profiles to manage draft visibility:
- **`development` (default)**: `draft-mode: visible` — drafts render and appear in listings. Used automatically by `quarto preview` and `quarto render` (no flags needed).
- **`production`**: `draft-mode: gone` — drafts are excluded entirely. **Must** be used when rendering for deployment.

Config files: `_quarto.yml` (base + profile group), `_quarto-production.yml` (production override).

## Commands
```bash
# Preview locally (drafts visible)
quarto preview

# Render locally (drafts visible)
quarto render

# Render single post
quarto render posts/likelihood.qmd

# Render for deployment (drafts excluded)
quarto render --profile production

# Deploy (render for production first, then push)
quarto render --profile production && git add -A && git commit -m "..." && git push
```

## Important Notes
- The `.idea/` directory should be in `.gitignore` (it's currently tracked — clean up)
- `_site/` is generated but `docs/` is the actual output dir; `_site/` can be gitignored
- CNAME file must stay in `docs/` for the custom domain to work
- Keep `_freeze/` committed for reproducibility without re-executing notebooks
- **Always add new package dependencies to `requirements.txt`** — whether for post code or data-ingestion scripts
