Fish farms produced 103 million tonnes of fish, crustaceans and molluscs in 2024, more than the world's wild catch of 92 million tonnes. Wild capture has hardly grown since 1990, staying between 84 and 96 million tonnes a year, while aquaculture has grown almost eightfold, from 13 million tonnes. Farming drew level with fishing in 2021 and has produced more every year since 2022. This dataset gives wild capture and aquaculture of aquatic animals and seaweeds for every country, each year since 1950, from the Food and Agriculture Organization of the United Nations (FAO).

## What stands out

- **China farms more than half the world's aquaculture**: 58 million tonnes of the 103 million in 2024, and it also lands the largest wild catch, 13 million tonnes.
- **The wild catch peaked at 96 million tonnes in 2018**, five times the 19 million of 1950.
- **Seaweed is more than a quarter of everything farmed in water**: 39 million tonnes of farmed seaweeds and other aquatic plants in 2024, against 1.3 million tonnes harvested wild.

## Data

- `data/fish-production-world.csv`: one row per year from 1950: world wild capture and aquaculture of aquatic animals, and wild and farmed seaweeds, in tonnes live weight.
- `data/fish-production-by-country.csv`: the same four measures for each country or territory and year, including former countries such as the USSR. Years in which a place produced nothing are left out.

Aquatic animals means fish, crustaceans, molluscs and other aquatic animals, as in FAO's yearbook totals; aquatic mammals, crocodiles, corals, sponges and pearls are left out. Aquaculture combines freshwater, brackishwater and marine farming. Weights are live weight, the whole animal as caught or harvested. Some figures are FAO estimates where countries did not report.

## Source and licence

Food and Agriculture Organization of the United Nations (FAO), [Global Fishery and Aquaculture Production Statistics](https://www.fao.org/fishery/en/collection/global_production), global production quantity, 1950 to 2024 (FishStat release 2026.1.0, March 2026). FAO licenses its statistical databases under [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/), with its [database terms of use](https://www.fao.org/contact-us/terms/db-terms-of-use/en), which also ask that the data not be used to suggest FAO endorsement or to promote a commercial enterprise. Source: FAO. 2026. Global production quantity, 1950-2024. FishStat data.

## Upkeep

Frozen snapshot of FAO release 2026.1.0, retrieved 19 December 2026. FAO publishes a new release each March. To rebuild, run `python3 scripts/build.py` (standard library only), pointing `URL` at the new release.
