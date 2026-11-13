# MORE-InSAR

A mechanism-controlled benchmark for interferometric phase restoration, integer-cycle recovery and ground-phase fidelity.

**Release preparation:** data archives exist and have been integrity-checked; public download URLs and a DOI have not yet been issued. DEM source lineage and inherited-code rights are under review.

## Data components

| Component | Contents | Role |
|---|---|---|
| Canonical core | 1,000 scenes, 512×512 | Terrain/radiometry inputs; original splits retained |
| Access observations | 96 simulated master/slave SLC pairs, four looks each | Reading and development examples, not the paper evaluation cohort |
| Recovery reproduction | 1,100 observations across 22 scenes and 44 conditions | Frozen paper renderer and reference reproduction; 35 qualified conditions / 875 observations |
| Real observations | Seven previously observed registered windows | Real-data diagnostics without independent phase ground truth |

Simulation uses real-source terrain and radiometry; simulated observations are not measured radar observations. Wishart is a statistical control. Nominal coherence is distinct from measured coherence and comparison qualification.

## Read a sample

Install `requirements-reader.txt`. Extract the core and observations archives into the same directory when they become available.

```python
import sys
sys.path.insert(0, "tools")
from read_pair import read_pair, aggregate
arrays, metadata = read_pair("/path/to/sample")
products = aggregate(arrays["master"], arrays["slave"])
```

Simulation arrays use `[look, row, column]`; real arrays use `[row, column]`. The interferometric convention is master times conjugate(slave). Reference validity and observation validity are distinct.

## Generation and evaluation

The complete generation, validation and evaluation tools are included in the versioned data package. The recovery supplement provides a separate frozen renderer and references for the paper cohort. Do not substitute the 96 access observations for that cohort. See `EXPERIMENT_DATA_MAP.csv`.

## Downloads and reproducibility

`downloads.json` lists verified filenames, sizes and hashes. URLs remain null until real uploads are verified. No DOI is claimed yet. After download compare SHA256 before extraction. Recent six-method result completion is not certified by covariance replay checks.

## Licensing

Original contributions use CC BY 4.0 (data) and MIT (code). Third-party assets retain upstream terms. Read `LICENSING_POLICY.txt`, `LICENSE-DATA.txt`, `LICENSE-CODE.txt`, and `THIRD_PARTY_NOTICES.txt`. The source inventory is not proof of authorship. Unverified inherited content is excluded from the original-contribution grant.

## Citation

The dataset citation, author list and version DOI will be added after metadata confirmation and Zenodo publication. Please do not cite a fabricated identifier.
