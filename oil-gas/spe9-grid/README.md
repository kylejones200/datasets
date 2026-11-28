# SPE9 comparative solution project grid (Eclipse GRDECL)

Files are in this folder.

| | |
|---|---|
| Coverage | 24 x 25 x 15 corner-point grid |
| Shape | Eclipse GRDECL deck |
| Source | Killough, Ninth SPE Comparative Solution Project, JPT 1995; Eclipse deck copyright 2015 Statoil |
| License | ODbL 1.0 (database), DbCL 1.0 (contents), stated in the file header |
| Refresh | Static. |

## Files

- `SPE9.GRDECL` (https://raw.githubusercontent.com/kylejones200/datasets/main/oil-gas/spe9-grid/SPE9.GRDECL)

## Load

```python
import pandas as pd
from pygeomodeling import load_spe9_data
```

## Notes

The bundled deck carries PERMX only. It has no PORO, PERMY, PERMZ or NTG keywords.

## Used by

- [Why Spatial Data Breaks Traditional Machine Learning (and how to fix it)](https://medium.com/@kyle-t-jones/why-spatial-data-breaks-traditional-machine-learning-and-how-to-fix-it-be217741b636)
