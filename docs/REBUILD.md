# Optional tools

Run these from the repository root after the [full rebuild](../README.md#rebuild-from-source-data).

- Run `python powerbi/build.py LocalReview --local` after the rebuild to generate a separate Power BI project linked to local files. Use a new name each time. Keep these copies private because they contain the local folder path.
- Run `python sql/build_load.py` after the rebuild for the [MySQL 8 workflow](PHASE4_SQL.md). Load only into a fresh instance.
- To render the existing brief on Windows with Segoe UI, run `python -m pip install -r requirements-reports.txt` and `python docs/phase9/brief.py`. This recreates the published PDF using fixed editorial text.
