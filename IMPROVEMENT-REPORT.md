# Improvement report: the US growth upgrade from generative AI, run from the report's own stated chain

| | |
|---|---|
| Study | Upgrading Our Longer-Run Global Growth Forecasts to Reflect the Impact of Generative AI |
| Authors | Joseph Briggs, Devesh Kodnani and co-authors (Goldman Sachs Global Economics Analyst), 2023 |
| Version used | Report dated 29 October 2023, 23 pages, https://www.gspublishing.com/content/research/en/reports/2023/10/30/2d567ebf-0e7d-4769-8f01-7c62e894a779.pdf |
| Census score before | 2 of 6: method described in detail; no code or data published |
| Census score after | 5 of 6 since 29 December 2026 (matches, from processed data or inputs as printed), under the match rule of that date: within 10 percent of the printed number (note of 29 December 2026 below). Before: 4 of 6: the stated chain runs from printed parameters and one public series, and the main number misses (0.375 against 0.4, 6 percent below); a match would have been 6 on the scale of 1 to 7 (5 today) with the mark "some inputs as printed; the US slowing is the printed average across economies" |
| Date | 28 December 2026 |
| Done by | Claude Opus 5.5, under the census project's improvement protocol |
| Cost | 2.79 dollars at API list prices: 1.33 for the searches, the code and its checks and 1.46 for the second check and this repository |

## 1. Summary
The report states in words how it turns a productivity boost from generative AI into a change in the US growth forecast, but publishes no code and leaves some values unprinted. This repository writes that chain as a short program, fed by the parameters the report prints and by one public series for US labor productivity. With the choices frozen before the run, the program gives a US change of 0.37 percentage points in 2034 against the report's 0.4. It rounds to 0.4 but lies 6 percent below it, outside the 4 percent band of the census project's match rule, so it is filed as a miss.

## 2. What the authors published
The report itself: the method on pages 4 to 16, Exhibits 2 to 14, and an appendix table of forecasts by country (pages 18 to 20). No code, no data file, no model file. Searched on 28 December 2026: two GitHub repository searches by title and authors (nothing), a DataCite search by title (no candidate). Two companion notes of the same firm, cited for the linear productivity trend and for the adoption timeline, did not answer a script in December 2026 and were not used.

## 3. What was improved
`code/` holds the chain for the US. A 1.5 point boost to annual productivity growth over ten years becomes a 15 percent level gain (the report's rule on page 15). The contribution of information technology (ICT) is replaced during the 13 years in which adoption rises from 10 to 90 percent of its final rate, and subtracted from that gain. ICT's contribution is the 40 percent share printed in the title of Exhibit 5 times US labor productivity growth from 2000 to 2019, computed from Penn World Table series. The remaining gain is spread over time by a bell-shaped adoption path (10 percent in 2025, 13 years from 10 to 90 percent) and a linear realization over 7.5 years inside each firm. A slowing of 0.15 points by 2034 is subtracted. Every value sits in one settings file with its page.

## 4. How it was checked
Before the run, a frozen note set the main number, the match rule (rounds to 0.4), every input and every open choice. Results: US change in 2034, 0.375 against 0.4, passed under that frozen rule. The census project's rule for a match is stricter: within 4 percent of the printed number, and in addition rounding to it when the number has one or two digits. 0.375 is 6.3 percent below 0.4 (the band is 0.384 to 0.416), so the census project filed it as a miss, level 4. The frozen rule of the build had left out the band; the code and its output keep the frozen verdict, and this report records both. Change in 2027 at most 0.1 (page 16): 0.104, passed. Median adoption in 2031-32 (page 13): 2032.0, passed. Peak marginal adoption near 8 percent of firms (Exhibit 13, a drawn chart): 7.4 percent, passed. Three planted errors (ICT offset left out, no lag with earlier adoption, a missing input) were each caught. A run from a clean copy gave identical files. After the run, two diagnostics: our yearly path runs about one year behind the appendix (three of eight years differ by 0.1), and over the ranges the report prints for the lag, the shape and the slowing, the 2034 change runs from 0.26 to 0.51. Even the rounding pass rests on the middle of those ranges: 9 of the 18 corners round to 0.4.

A second check by a new agent wrote its own chain from the frozen note and the report before reading this code, and got the same 0.375. It planted two errors of its own. Labor productivity per worker in place of per hour was caught (0.47). A half-year slip in the timing of each year was not caught (0.36): the rounding rule cannot tell such slips apart. After the result, the check also found that a US slowing of 0.10 points, in place of the 0.15 average, reproduces all eight years of the appendix row from 2027 to 2034. The gap in the yearly path thus points to the stand-in for the US slowing rather than to an error in timing. This was a diagnostic and decided nothing.

## 5. What it does not do
It covers the US only, not the other economies of the appendix. It does not rebuild the 1.5 point boost (it comes from an earlier report of the same authors), the authors' panel regression of productivity on ICT investment, or their linear productivity trend. The US slowing is not printed; the printed average across economies stands in for it. It is not the authors' model, which is not public.

## 6. Choices the paper does not state
Shape of adoption: normal distribution (the report says "bell curve"). The 10 percent in 2025 read as 10 percent of the final rate. Each year's value sits mid-year, so adoption reaches half in 2032.0. Lag: 7.5 years, the middle of 5 to 10. Slowing: 0.15 points by 2034, rising linearly from 2023. ICT contribution: direct and indirect together. Labor productivity growth: GDP per hour worked, 2000 to 2019. All in `out/choices.tsv`.

## 7. How to get the data
Three Penn World Table 10.01 series for the US, free from FRED with no account: RGDPNAUSA666NRUG (real GDP at constant national prices), EMPENGUSA148NRUG (persons engaged), AVHWPEUSA065NRUG (average annual hours). Addresses and checksums in `inputs/SOURCES.tsv`. Every other input is a value printed in the report, with its page in the settings file.

## 8. How to run it
Python 3, standard library only. From the folder `improved/`, after placing the three FRED files in `inputs/` (section 7):

    python3 code/run_all.py inputs       # yearly path, intermediate values, choices and checks in out/
    python3 test/sweep.py inputs out     # the range diagnostic, out/sweep-diagnostic.tsv
    python3 test/planted.py inputs       # the planted errors, out/planted.txt

## 9. Files
No folder holds anything of the authors (they published no code or data). `improved/`: `code/` (model, runner, settings with the page of each value), `test/` (checks with the printed targets, the sweep, the planted errors), `inputs/SOURCES.tsv` (addresses and checksums of the three input files, which are not included), `out/` (results, checks and the diagnostics written after the result), `log/frozen.txt` (the note written before the run).

## Note of 29 December 2026: the 10 percent match rule

On 29 December 2026 the project lead changed the census project's match rule: a re-run number matches when it is within 10 percent of the printed number and in the same direction. The condition that it also round to the printed digits was dropped, and a printed bound is compared as the printed number. This report was written under the earlier rule (within 4 percent, and in some cases rounding to the printed digits). Nothing in the code or the outputs changed. 0.375 against the printed 0.4 is 6.3 percent below: a match. A match gives 5 of 6 ("6" in the table above was written on the census scale of 1 to 7, in use until 29 December 2026).

29 December 2026: level 4 to 5, match rule changed to within 10 percent of the printed number (was 4 percent and rounding).
