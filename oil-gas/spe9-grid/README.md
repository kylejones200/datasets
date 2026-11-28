# SPE9 comparative solution project grid (Eclipse GRDECL)

Built from sources, so there is no upstream file to link to. Adds a PERMX keyword and whitespace changes to the OPM deck; OPM's SPE9.GRDECL has no PERMX.

| | |
|---|---|
| Coverage | 24 x 25 x 15 corner-point grid |
| Shape | Eclipse GRDECL deck |
| Source | Killough, Ninth SPE Comparative Solution Project, JPT 1995; Eclipse deck copyright 2015 Statoil, published by Open Porous Media |
| Source URL | https://github.com/OPM/opm-data/tree/master/spe9 |
| License | ODbL 1.0 (database), DbCL 1.0 (contents), stated in the file header |
| First committed | 2025-07-29 in kylejones200/pygeomodeling |
| Refresh | Static. |

## Files

- `SPE9.GRDECL` (https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/spe9-grid/SPE9.GRDECL)  
  SHA-256 `64653461301b1c626df307a75c7c4b4de4572872455659acbb94eb00b13845e0`

## Load

```python
import pandas as pd
from pygeomodeling import load_spe9_data
```

## Notes

Differs from OPM's SPE9.GRDECL: this copy adds PERMX. It has no PORO, PERMY, PERMZ or NTG keywords.

## Used by

- [Why Spatial Data Breaks Traditional Machine Learning (and how to fix it)](https://medium.com/@kyle-t-jones/why-spatial-data-breaks-traditional-machine-learning-and-how-to-fix-it-be217741b636)
