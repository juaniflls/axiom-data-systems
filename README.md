# Axiom Data Systems
### Microeconomic simulation & computational economics

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white) ![Status](https://img.shields.io/badge/Research-reproducible-16766B)

**An applied microeconomics and data science case study of a simulated cloud infrastructure firm in Cartago, Costa Rica.** Developed for EC-400 (Microeconomics II), Universidad Fidélitas. The public portfolio edition contains original computational models, synthetic datasets, documented public reference data and reproducible results; it does not redistribute classroom transcripts or teaching slides.

## Economic viability frontier

![Economic viability frontier: optimized monthly profit as a function of price and fixed costs](resultados/figuras/13_frontera_viabilidad.png)

*8,181 hypothetical price–fixed cost combinations. The zero-profit contour separates profitable from loss-making configurations under fixed marginal-cost parameters and capacity. The marker represents the partially calibrated baseline.*

## Research question

How can a price-taking cloud infrastructure firm optimize production, investment and resource allocation while evaluating uncertainty, market equilibrium, market power, differentiation, social welfare and ethical constraints?

The modeled service is a reserved virtual machine-month (2 vCPU, 4 GiB RAM, 720 hours). A competitive market is a simplifying analytical benchmark, not a claim about the actual structure of the Costa Rican cloud industry.

## Key findings

| Monthly metric | Teaching baseline | Partially calibrated baseline |
|---|---:|---:|
| Equilibrium price (CRC / VM-month) | 15,333.33 | 14,450.00 |
| Firm output (VM-months) | 733.33 | 826.59 |
| Total revenue (CRC) | 11,244,444 | 11,944,184 |
| Economic profit (CRC) | +688,889 | −1,430,662 |

At the calibrated price, a hypothetical combined automation and support-optimization strategy yields CRC 718,978 in monthly economic profit at capacity. The result depends on assumed savings and investment costs. In 500 parameter-uncertainty simulations, 94% of baseline runs produce losses; this is a conditional simulation result, not a forecast or empirical probability of failure.

## Research outputs

| Output | Scope |
|---|---|
| [Executed Jupyter notebook](Axiom_Data_Systems.ipynb) | Twelve course topics, mathematical derivations, calculations and visualizations |
| [Configuration](config.json) | Explicit central assumptions and reproducible random seed |
| [Input data](datos/) | Published commercial prices, server benchmark, electricity tariff and aggregate course metadata |
| [Results](resultados/) | 67 CSV outputs, including three catalogs |
| [Figures](resultados/figuras/) | 49 distinct figures in PNG and SVG |
| [Validation results](resultados/validaciones.csv) | 69 internal checks, including three aggregate metadata checks |
| [Figure catalog](resultados/catalogo_figuras.csv) | Figure paths for reuse |

## Selected visualizations

| Competitive equilibrium | Strategy robustness |
|:---:|:---:|
| ![Supply and demand equilibrium](resultados/figuras/07_equilibrio_mercado.png) | ![Profit sensitivity across strategies](resultados/figuras/13_robustez_estrategias.png) |
| **Heterogeneous firms** | **Parameter uncertainty** |
| ![Simulated firm profits](resultados/figuras/13_firmas_heterogeneas.png) | ![Monte Carlo profit distribution](resultados/figuras/11_incertidumbre.png) |

## Methods

The notebook progresses from economic assumptions and constrained optimization to consumer theory, producer theory, cost curves, perfect competition, game theory, Walrasian exchange, welfare, public goods and externalities. Extensions include heterogeneous-agent market clearing, PCHIP interpolation of observed server power, sensitivity analysis, and Monte Carlo experiments. The main model uses continuous quantities with a physical capacity constraint. Separate illustrative models are explicitly distinguished from the main scenario.

## Data provenance and limitations

- Observed reference inputs: [DigitalOcean](https://www.digitalocean.com/pricing/droplets), [PartVPS](https://partvps.com/es/vps/san-jose-costa-rica), [Navégalo](https://navegalo.com/cloud-servers), [SPECpower 2025](https://www.spec.org/power_ssj2008/results/res2025q1/power_ssj2008-20250310-01503.html) and [JASEC tariff schedule](https://www.jasec.go.cr/wp-content/uploads/2021/04/TARIFAS-VIGENTES-2026-JASEC-RE-0072-IE-2025.pdf). Commercial observations are dated November 27, 2026 in the input CSV. Plans are not exactly equivalent.
- The firm, budgets, preferences, labor costs, market size and most internal costs are synthetic. The exchange rate of CRC 500/USD is an assumption. No transaction microdata or cloud utilization traces were used to estimate demand.
- Academic cutoff: December 10, 2026. Monopoly and monopolistic competition are included as explicitly separate counterfactuals. Course coverage is thematic, not certification of every classroom equation.
- No personal classroom data or institutional course documents are included. Original source documents remain with the author. No open-source license has been granted by default; upstream references remain subject to their own terms.

## Reproduce locally

Use Python 3.13 from the repository root. Tested with Python 3.13.5; direct dependencies are pinned.

```bash
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/reproduce.py
python scripts/verify.py
```

`reproduce.py` runs the entire notebook and rewrites its saved outputs and result tables/figures. `verify.py` checks the original snapshot's output counts and economic accounting identities. If intentionally changing sample size or adding topics, update corresponding validation expectations. GitHub Actions also runs these steps on pushes and pull requests, uploading regenerated outputs as a workflow artifact; it does not modify the repository.

## Publication from macOS

Run `bash publish.sh --private` to create a private repository, or `bash publish.sh --public` to make the reviewed portfolio snapshot public. The script checks the package against its SHA-256 manifest, installs GitHub CLI via Homebrew only if needed, uses browser authentication if necessary, creates a local commit and a **new** repository under the signed-in account. It stops rather than overwriting an existing repository. The script may request GitHub's workflow permission. Review the files before making them public, particularly before academic submission. See [PUBLICACION.md](PUBLICACION.md).

## Language

Research notebook, datasets and labels: Spanish. Portfolio README: English for international accessibility.

## V4 — Market structures (December 2026)

The original 40 figures and competitive baseline are retained. Nine new figures and ten tables cover single-price monopoly, perfect and segment-based discrimination, welfare, natural monopoly regulation, rent dissipation, short- and long-run monopolistic competition, advertising, innovation erosion, investment and differentiation viability. [New model code](scripts/estructuras_v4.py). All new parameters are synthetic. The sectoral monopoly consolidates 20 identical plants; the differentiated firm has residual demand and limited market power. These two scopes must not be confused.

![Monopoly equilibrium](resultados/figuras/14a_monopolio_equilibrio.png)

![Differentiation viability frontier](resultados/figuras/15d_frontera_diferenciacion.png)

## Interactive defense

[Presentation HTML](Presentaci%C3%B3n/Axiom_Presentacion.html) · [Generator notebook](Presentaci%C3%B3n/Axiom_Presentacion_Generador.ipynb). The self-contained HTML includes all 49 figures as presentation-resolution copies, the original competitive viability laboratory, a new differentiation laboratory, 23 core slides, three appendices and a configurable 30-minute countdown. Download the HTML and open it in a browser (no live server is required). The generator writes only the presentation HTML.
