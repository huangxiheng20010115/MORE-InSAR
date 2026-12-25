<h1 align="center">MORE-InSAR</h1>

<p align="center"><strong>A Mechanism-Controlled Multi-Observable Benchmark for Phase Restoration and Unwrapping</strong></p>

<p align="center">
  <a href="#choose-a-record-supplement-s2-a">Downloads</a> &nbsp;·&nbsp;
  <a href="#dataset">Dataset</a> &nbsp;·&nbsp;
  <a href="#read-a-sample-from-the-scene-collection">Read a sample</a> &nbsp;·&nbsp;
  <a href="#training-a-new-method-supplement-s2-b">Training</a> &nbsp;·&nbsp;
  <a href="#reproduce-the-papers-comparisons">Reproduction</a>
</p>

MORE-InSAR lets researchers evaluate interferometric phase restoration and unwrapping separately or as a processing chain. It combines controlled simulations, measured Sentinel-1 interferograms and semi-simulated pairs with known phase increments.

![Map of the 16 scene source groups and six measured regions, with fringe statistics and ten wrapped surface phase examples](https://cdn.jsdelivr.net/gh/huangxiheng20010115/MORE-InSAR@364982bb5155e545f175940b49ddce6bb71e80b7/assets/fig01-geographic-coverage.png)

<p align="center"><em>Fig. 1. Geographic coverage and fringe diversity in MORE-InSAR.</em></p>

## Choose a record (Supplement S2-A)

| Goal | Download | What it provides |
|---|---|---|
| Develop a method | [Scene collection](https://doi.org/10.5281/zenodo.24190813) | 1,000 base scenes, seven measured windows and 96 examples for testing the data interface |
| Generate the paper’s simulated observations | [Reproduction supplement](https://doi.org/10.5281/zenodo.24249148) | 22 scenes, 1,100 recipes, 44 reference configurations, per-look export and covariance replay. Earlier results cover Raw and five filters. |
| Reproduce the paper’s tables and figures | [Evaluation archive](https://doi.org/10.5281/zenodo.25620752) | Scores for all seven phase inputs, including Noise2Fringe, five-solver comparisons, scene assignments, phase injections and the geometry study |

## Dataset

Each 512 × 512 base scene combines a Copernicus GLO-30 surface with two radar-derived power maps. The 16 source groups span six continents. NISAR L-band data supply intensities for 895 scenes and Sentinel-1 C-band data for 105.

**Simulations:** each observation contains four paired complex looks. The five models are a complex Gaussian statistical control (Wishart), thermal noise, spectral mismatch, temporal decorrelation and volume scattering.

![Shared terrain and radiometry, five observation models, and the corresponding products and phase references](https://cdn.jsdelivr.net/gh/huangxiheng20010115/MORE-InSAR@364982bb5155e545f175940b49ddce6bb71e80b7/assets/fig02-controlled-observations.png)

<p align="center"><em>Fig. 2. From a shared scene to paired observations and references.</em></p>

**Measured observations:** seven Sentinel-1 windows in six regions support spatial phase consistency checks without independent phase truth. Shanghai and Guangdong share radar products with the simulation inputs.

**Semi-simulated pairs:** six local and six external terrain-phase injections use measured residual backgrounds from Chuanxi and Lhasa. The known quantity is the injected phase increment (Supplement S7).

![Local DEM, Sentinel-1 phase, residual background, injected phase and semi-simulated observation for Chuanxi and Lhasa](https://cdn.jsdelivr.net/gh/huangxiheng20010115/MORE-InSAR@364982bb5155e545f175940b49ddce6bb71e80b7/assets/fig11-semi-simulation.png)

<p align="center"><em>Fig. 11. Construction of semi-simulated observations in Chuanxi and Lhasa.</em></p>

### Dataset composition and experimental use (Table II)

| Experiment | Observations | Comparison |
|---|---|---|
| [Complete simulation set](review/evaluation_manifest.csv) | 1,100 | 22 scenes (11 groups) × two target coherences (0.5, 0.7) × five models × five realizations |
| [Main evaluation set](inputs/qualification.csv) | 875 | 35 of 44 scene–target conditions passed coherence matching, covering 18 scenes in ten groups. Raw and six filters with SNAPHU yield 6,125 outputs. |
| Paired solver subset | 175 | Realization 91000 of the matched set. Each of five solvers processes the same 1,225 phase maps across seven inputs. |
| Noise-free control | 18 wrapped surface phase maps | Three conventional solvers and WaveUNet |

Use `passed` and `nested` in the observation manifest for the main and paired solver subsets, respectively. Keep the nine unmatched conditions in the full set. The 5,250 paired comparisons underlying Fig. 9 compare six filters against Raw; the earlier supplement's 5,250 outputs instead count Raw and five filters.

## Read a sample from the scene collection

![First paired complex look, four-look products and phase references for a simulated Volume observation over the Atacama Altiplano](https://cdn.jsdelivr.net/gh/huangxiheng20010115/MORE-InSAR@364982bb5155e545f175940b49ddce6bb71e80b7/assets/fig03-data-products.png)

<p align="center"><em>Fig. 3. Atacama Altiplano, scene 00763. Volume model, target coherence 0.5, realization 91000.</em></p>

Install `requirements-reader.txt`. Extract the core and observations archives into the same directory.

```python
import sys
sys.path.insert(0, "tools")
from read_pair import read_pair, aggregate
arrays, metadata = read_pair("/path/to/sample")
products = aggregate(arrays["master"], arrays["slave"])
```

Simulation arrays use `[look, row, column]`; real arrays use `[row, column]`. The interferometric convention is master times conjugate(slave). Reference validity and observation validity are distinct.

## Training a new method (Supplement S2-B)

Use the **role** column of [scene_roles.csv](geography/scene_roles.csv), not the historical `legacy` labels. The paper proposes this split for future development. None of the methods evaluated in the paper was trained on this split.

| Role | Scenes | Use |
|---|---:|---|
| train | 283 | Fit on East African Rift, Sahara and Patagonia icefield scenes. |
| validation | 62 | Select checkpoints, hyperparameters and thresholds on Iceland. |
| evaluation | 22 | Evaluate frozen methods on two scenes per source group. |
| reserve | 633 | Exclude 598 additional windows in evaluation groups and 35 Guangdong windows sharing measured products from fitting and selection. |

All models, targets and draws inherit the role of the parent scene. The [96 interface examples](geography/example_roles.csv) use a different generator and are excluded from training and scoring. For the benchmark inputs, follow the [replay instructions](https://zenodo.org/records/24249148/files/REPRODUCTION_QUICKSTART.txt?download=1): use `export_looks.py` for paired complex arrays or `replay.py` for covariance products.

## Reproduce the paper's comparisons

[Download MORE-InSAR_Evaluation.zip](https://github.com/huangxiheng20010115/MORE-InSAR/raw/main/MORE-InSAR_Evaluation.zip) (27.3 MB) · [Zenodo archive and citation: 10.5281/zenodo.25620752](https://doi.org/10.5281/zenodo.25620752)

This standalone archive reproduces Tables V and VI and Figures 8 and 9 from saved scores. The default run does not require the full scene collection, a GPU or access to the original server.

Extract the ZIP, then run the following in a Python 3.12 environment:

```sh
cd MORE-InSAR_Evaluation
python -m pip install -r requirements.txt
python reproduce.py
```

See `results/table_V.csv`, `results/table_VI.csv`, `fig8/Figure8.pdf` and `fig9/Figure9.pdf`. The archive's README maps additional analyses to the paper, including the geographic split, semi-simulated experiments and the equal-range geometry study.

## Attribution

Cite the Zenodo records for the data, generator and evaluation records you use. See [downloads.json](downloads.json) for the file list. Original data contributions use [CC BY 4.0](LICENSE-DATA.txt) and original project code uses the [MIT license](LICENSE-CODE.txt). Third-party data, software and weights retain their own terms. See [source notices](THIRD_PARTY_NOTICES.txt) and the [licensing policy](LICENSING_POLICY.txt).
