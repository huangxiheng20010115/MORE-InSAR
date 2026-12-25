# MORE-InSAR

MORE-InSAR pairs complex radar observations with phase references to evaluate phase restoration, unwrapping and their combination.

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

- **Restoration and SNAPHU:** 875 matched observations × 7 inputs (Raw and six filters, including Noise2Fringe) give 6,125 outputs.
- **Five unwrapping methods:** 175 of those observations share the first realization. This subset is not an additional set of independent scenes.

## Data and generation tools

| Archive | Contents |
|---|---|
| [Scene collection · Zenodo](https://doi.org/10.5281/zenodo.24190813) | 1,000 base scenes, 96 four-look examples and seven measured windows |
| [Recovery generator · Zenodo](https://doi.org/10.5281/zenodo.24249148) | 22 scenes, 1,100 observation recipes, reference configurations, replay tools and the earlier results for Raw and five filters |

The 96 examples illustrate the data interface. Use the recovery generator for the paper's 44 scene–target conditions, of which 35 passed the coherence criterion. Measured windows support diagnostics without independent phase truth. Simulation uses real-source terrain and radiometry. Wishart is a statistical control.

## Read a sample

Install `requirements-reader.txt`. Extract the core and observations archives into the same directory.

```python
import sys
sys.path.insert(0, "tools")
from read_pair import read_pair, aggregate
arrays, metadata = read_pair("/path/to/sample")
products = aggregate(arrays["master"], arrays["slave"])
```

Simulation arrays use `[look, row, column]`; real arrays use `[row, column]`. The interferometric convention is master times conjugate(slave). Reference validity and observation validity are distinct.

## Attribution

Cite the Zenodo records for the data, generator and evaluation records you use. See [downloads.json](downloads.json) for the file list. Original data contributions use [CC BY 4.0](LICENSE-DATA.txt) and original project code uses the [MIT license](LICENSE-CODE.txt). Third-party data, software and weights retain their own terms. See [source notices](THIRD_PARTY_NOTICES.txt) and the [licensing policy](LICENSING_POLICY.txt).
