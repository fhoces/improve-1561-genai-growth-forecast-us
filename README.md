# Improvement of "Upgrading Our Longer-Run Global Growth Forecasts to Reflect the Impact of Generative AI" (Briggs, Kodnani and co-authors, Goldman Sachs)

Global Economics Analyst, Goldman Sachs Global Investment Research, 29 October 2023.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

**Level since 29 December 2026: 5 of 6.** The census project's match rule changed that day to within 10 percent of the printed number, with no rounding condition; see the note of that date at the end of the report. 29 December 2026: level 4 to 5, match rule changed to within 10 percent of the printed number (was 4 percent and rounding).

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the report
by the census project, for the chain that turns the report's productivity boost from generative AI into the change in the US growth forecast for
2034. Everything is in `improved/`. It holds none of the authors' materials and no input data.

## Where to get the original materials

- **The report**: https://www.gspublishing.com/content/research/en/reports/2023/10/30/2d567ebf-0e7d-4769-8f01-7c62e894a779.pdf. The authors
  published no code and no data for it. Section 2 of the report lists the places searched.
- **US labor productivity** (Penn World Table 10.01, public, through FRED with no account):
  - https://fred.stlouisfed.org/graph/fredgraph.csv?id=RGDPNAUSA666NRUG (real GDP at constant national prices)
  - https://fred.stlouisfed.org/graph/fredgraph.csv?id=EMPENGUSA148NRUG (persons engaged)
  - https://fred.stlouisfed.org/graph/fredgraph.csv?id=AVHWPEUSA065NRUG (average annual hours worked)
- Every other input is a value printed in the report; `improved/code/settings.json` gives its page.

## Running

Python 3, standard library only. From `improved/`, with the three files above saved in `inputs/` under their series names
(for example `inputs/RGDPNAUSA666NRUG.csv`):

    python3 code/run_all.py inputs       # the US change by year and the checks
    python3 test/sweep.py inputs out     # the change in 2034 over the ranges the report prints (diagnostic)
    python3 test/planted.py inputs       # planted errors that the checks must catch
