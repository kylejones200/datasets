# librosa example recording "trumpet" (Mihai Sorohan, solo trumpet loop)

Not hosted here. Download from the original source with `python scripts/fetch.py librosa-trumpet-example`.

| | |
|---|---|
| Coverage | One mono clip of about 5 seconds |
| Shape | Ogg Vorbis audio |
| Source | Mihai Sorohan, "Jazz Trumpet Loops Pack in F 90 bpm", Freesound 77711, redistributed in librosa/data |
| Source URL | https://freesound.org/s/77711/ |
| License | CC BY 3.0 |
| Refresh | python scripts/fetch.py librosa-trumpet-example |

## Files

- `sorohanro_-_solo-trumpet-06.ogg`  
  SHA-256 `8374466fd3951d24509da6e799b132a0db0bdeda69d99c69d989a6888d3d727d`

## Load

```python
import pandas as pd
import librosa
y, sr = librosa.load(librosa.example("trumpet"))
```

## Used by

- Emotion and Sentiment Analysis in Music (draft)
- Harmonic and Chord Progression Modeling (draft)
