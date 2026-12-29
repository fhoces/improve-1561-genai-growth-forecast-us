# Generative AI and the US growth forecast (Goldman Sachs, October 2023): code written from the report

The report and what this code does, with its checks: [../IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

- `code/settings.json`: every value of the chain, with its page in the report.
- `code/model.py`: US labor productivity growth 2000 to 2019 from the three Penn World Table series, the ICT offset, the adoption path and the lag inside each firm, and the change by year.
- `code/run_all.py`: one command, `python3 code/run_all.py inputs`; writes `out/` and runs `test/check.py`.
- `test/check.py`: the printed targets (the change in 2034, the change in 2027, the adoption median, the peak of marginal adoption) and the checks.
- `test/sweep.py` and `test/planted.py`: the diagnostic over printed ranges and the planted errors.
- `log/frozen.txt`: the note written before the first run.
