# Crime analysis with Spark SQL

A portfolio edition of the crime-analysis portion of a big-data coursework notebook. It uses Spark DataFrames for cleaning, SQL aggregates and window functions for area/month/LSOA comparisons, and Matplotlib for charts. The loan task is kept separate.

## Work preserved

The selected original code retains missing crime IDs and outcomes, excludes missing LSOA names only from LSOA analysis, computes monthly extrema with deterministic tie-breaking, ranks five LSOAs per area, and compares crime-type shares. It does not population-normalize counts or estimate individual risk. The split, privacy cleanup, provenance records and synthetic checks were added during portfolio preparation; original analytical code was retained.

## Reproduce the verified milestone

Use Python 3.11 and Java 17, with `JAVA_HOME` pointing to your JDK. Install `requirements.txt`, then run:

```console
python verify_synthetic.py
```

This runs the preserved cleaning and SQL cells on six explicitly synthetic records. Five checks passed with Spark 4.3.0: area totals, blank/null LSOA filtering, monthly total conservation, top LSOA/dominant crime type, and deterministic month tie-breaking. It does not execute the original dataset or plotting cells. `synthetic-verification.json` records this limited result. Requirements reflect the environment used for these checks, not a recovered original lockfile.

On restricted Windows installations, point `TEMP` and `TMP` to a writable directory before launching Python. The first verification attempt could not write the Spark launcher file in the user temporary directory; using a workspace temporary directory resolved that failure. Missing optional native Hadoop/winutils warnings remained, but these SQL checks completed successfully.

## Historical chart and missing data provenance

![Historical monthly counts](figures/monthly-trends-historical.png)

This is an existing coursework figure, copied without changing the image. Its labels describe 2024–2025 and three police areas. It was not regenerated in this release and is not presented as independently verified official crime statistics. The exact assignment dataset's source URL and redistribution terms have not been recovered. No raw data, assignment ZIP, student identifier or original PDF is distributed.

To rerun the complete notebook, obtain the authorized original dataset separately and place `Part A_Crime Dataset.zip` beside `analysis.ipynb`, then run the notebook in order. Expected columns include `Month`, `Reported by`, `LSOA name`, `Crime type`, and `Context`; the retained notebook uses the original ZIP-loading cell. Use only a trusted archive. A different dataset may produce different results. The complete original-data run is **not verified by this release**.

## Provenance and limits

`provenance.json` maps retained cells to the original notebook hash. Execution counts, outputs, cell identifiers and metadata were removed; original local files were preserved. The historical chart hash is recorded separately. Spark, NumPy, pandas, Matplotlib and IPython are dependencies, not original implementations. No upstream repository or original software-version lock was retained with the coursework. This repository does not claim ownership of the source dataset or grant a license to redistribute it.

[Two additional historical aggregate charts](figures/README.md) preserve the original LSOA ranking and crime-type composition plots, with the same missing-data-provenance and no-rerun limitations.
