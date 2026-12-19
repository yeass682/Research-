# Fact-check: uploaded "Toyota Atlas 2010–2026" (v223)

The upload is a CSV of 588 Tacoma and Tundra configuration rows (2010–2026) with a guide. Each row cites a source URL.

The rows were checked three ways:

1. **Against the cited page.** `tools/tow_verify.py` compared rows with local copies of the cited pages.
2. **Against the Cars.com trim tables on the site.** These cover Tacoma 2014–26 and Tundra 2014–26.
3. **Against Toyota's 2026 Tundra source book.**

## Cited pages that could be read

Only 6 of the 35 cited sources could be read. Each was fetched once:

- the 2014, 2016 and 2019 Tacoma brochures
- the 2016 and 2017 Tundra brochures
- a Toyota dealer page for the 2026 Tacoma

The rest failed or weren't fetched:

- **403:** toyota.com, toyotacertified.com and the dealereprocess CDN.
- **404:** the 2019 Tundra brochure.
- **503:** the 2010 Tacoma mirror.
- **Not fetched:** 5 sources sit on hosts this project doesn't fetch. Single fallback copies of those years on the dealereprocess CDN returned 403 or 404.

| Result | Rows |
|---|---|
| Figure confirmed on the cited page, on the row's own engine line and drive slot | 78 (all brochure rows: 2014/2016/2019 Tacoma, 2016/2017 Tundra) |
| Figure on the cited page, which groups configurations, so it can't be tied to one row | 21 (2026 Tacoma dealer page) |
| Figure not found on the cited page | 0 |
| Cited page not readable | 489 |

The two "Manual via dealer… check certification label" rows (2026 Tacoma Double Cab 5-ft. 4WD automatic, SR5 and TRD Sport, 6,300 lb) match the dealer page. That page quotes the owner's manual at 6,300 lb and toyota.com at 6,400 lb. The site now marks this as a disagreement.

## Annual peaks (the guide's cross-check table)

All the peaks that could be checked hold:

| Model | Years | Peak | Result |
|---|---|---|---|
| Tacoma | 2014 | 6,500 lb | Confirmed by Toyota's brochure |
| Tacoma | 2016 | 6,800 lb | Confirmed by Toyota's brochure |
| Tacoma | 2018–26 | 6,800 lb, then 6,500 lb | Confirmed by Cars.com |
| Tundra | 2014–17 | 10,500 lb | Confirmed by brochures and Cars.com |
| Tundra | 2018–21 | 10,200 lb | Confirmed by Cars.com |
| Tundra | 2022–26 | 12,000 lb | Confirmed by Cars.com and Toyota's 2026 source book |

Tacoma 2010–13 and 2015, and Tundra 2010–13, could not be checked.

## Rows that disagree with other sources

**Tundra 2026, TRD Pro.** The atlas gives 11,175 lb; Toyota's source book gives 11,130. The atlas figure matches Cars.com's February 2026 towing article. The site shows Toyota's figure with a "Sources differ" note.

**Tundra 2026, Capstone.** The atlas gives 10,340 lb; Toyota's source book gives 10,290. This is the same situation as the TRD Pro, handled the same way.

**Tundra 2025–26, Double Cab 8.1-ft. SR5 4x2: 11,370 lb.** This configuration is in neither Toyota's 2026 source book nor Cars.com's 2025–26 trim tables. The figure appears in Cars.com's 2026 article, whose table has bed labels that don't fit the Tundra (for example, "CrewMax 8.1-foot long bed"). It is not used.

**Tundra 2026, CrewMax Platinum hybrid 4x2: 11,380 lb.** Not in Toyota's source book. It is not used.

**Tundra 2025, CrewMax 6.5-ft. Platinum 4x2: 11,180 lb.** Cars.com's 2025 table has only the 4WD (10,890 lb). It is not used.

**Tacoma 2018–23, Double Cab Limited 4x2: 6,600 lb.** Cars.com lists 6,700 lb. Toyota's 2019 brochure agrees with the atlas (6,600), so 2019 carries a note on the site.

**Tundra 2018–19, Double Cab 8.1-ft. SR/SR5 4x2 and CrewMax Limited.** The atlas gives 10,100 / 9,400 / 8,800 lb; Cars.com gives 10,200 / 9,500 / 8,900. The atlas's sources (2018 and 2019 brochures) returned 403 and 404, so this is left unresolved.

**Tacoma 2025, Double Cab SR 4WD manual: 6,400 lb.** Cars.com's 2025 table lists 3,500 lb. For 2026, Cars.com and the dealer page both give 6,400. The 2025 Cars.com row now carries a note.

**Tacoma 2014–17, V6 Tow Package rows.** Cars.com lists 3,500 lb, which Toyota's brochures show is the rating without the package. This is explained on each year's page, so it isn't an error in the atlas.

## What went on the site

Toyota's own documents went in as research batch 29 (177 rows, `batch-29-toyota-brochures.csv`):

- the 2014, 2016 and 2019 Tacoma brochures
- the 2016 and 2017 Tundra brochures
- the 2026 Tundra source book, which adds the i-FORCE MAX hybrid table that Cars.com lacks

Atlas rows whose cited page could not be read were not copied. Where those rows bring a figure that no readable source has, they are listed above and not used.
