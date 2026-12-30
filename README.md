# daily-landscapes

Landscape photos from around the world for a daily picture card. Every photo
comes from Wikimedia Commons and is in the **public domain** or released under
**CC0**, so it can be reused freely. Photos are resized to 1000 px wide.

`photos.json` lists every photo with its place, country, camera coordinates
(latitude / longitude), author, license and source page.

A photo can be shown through jsDelivr, for example:

```
https://cdn.jsdelivr.net/gh/jinn2005-pixel/daily-landscapes@main/photos/001-moraine-lake.jpg
```

## Weekly photo

The workflow `.github/workflows/add-photo.yml` runs every Monday at 08:00
Taipei time (and can be started by hand from the Actions tab). It runs
`scripts/add_photo.py`, which picks one new Featured Picture from Wikimedia
Commons that is public domain or CC0, has camera coordinates and is
landscape-shaped, prefers places outside Europe, and adds it to `photos/`
and `photos.json`. Photos added this way are marked `"auto": true` and
were not looked at by a person first.

## Photos

| # | File | Place | Author | License | Source |
|---|------|-------|--------|---------|--------|
| 1 | [001-moraine-lake.jpg](photos/001-moraine-lake.jpg) | Moraine Lake, Banff National Park, Canada | Gorgo | Public domain | [Commons](https://commons.wikimedia.org/wiki/File:Moraine_Lake_17092005.jpg) |
| 2 | [002-ciucas-peak.jpg](photos/002-ciucas-peak.jpg) | Ciucaș Peak, Romania | David Marcu | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:Alone_in_the_unspoilt_wilderness_(Unsplash).jpg) |
| 3 | [003-kuznetsk-alatau.jpg](photos/003-kuznetsk-alatau.jpg) | Kuznetsk Alatau, Siberia, Russia | Dmitry A. Mottl | Public domain | [Commons](https://commons.wikimedia.org/wiki/File:Kuznetsk_Alatau_1.jpg) |
| 4 | [004-mount-ida-crete.jpg](photos/004-mount-ida-crete.jpg) | Mount Ida and the Messara plain, Crete, Greece | Jebulon | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:Mount_Ida_chain_Messara_plain_from_Phaistos_Crete_Greece.jpg) |
| 5 | [005-murlough-bay.jpg](photos/005-murlough-bay.jpg) | Murlough Bay, United Kingdom (Northern Ireland) | Salvatore Gerace | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:Murlough_bay_(48770060832).jpg) |
| 6 | [006-san-juan-valley.jpg](photos/006-san-juan-valley.jpg) | San Juan Bautista Valley, Margarita Island, Venezuela | Wilfredo Rodríguez (Wilfredor) | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:San_Juan_Valley.jpg) |
| 7 | [007-scuol-motta-naluns.jpg](photos/007-scuol-motta-naluns.jpg) | Motta Naluns, Scuol, Switzerland | Agnes Monkelbaan | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:Scuol-Motta_Naluns,_15-09-2023._(actm.)_09.jpg) |
| 8 | [008-komargorod-pond.jpg](photos/008-komargorod-pond.jpg) | Komargorod pond, Ukraine | George Chernilevsky | Public domain | [Commons](https://commons.wikimedia.org/wiki/File:Komargorod_pond_2013_G3.jpg) |
| 9 | [009-el-torcal.jpg](photos/009-el-torcal.jpg) | El Torcal de Antequera, Spain | Jebulon | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:Rocks_El_Torcal_de_Antequera_karst_Andalusia_Spain.jpg) |
| 10 | [010-trommekilen-sunset.jpg](photos/010-trommekilen-sunset.jpg) | Sunset over Trommekilen, Lysekil, Sweden | W.carter | CC0 | [Commons](https://commons.wikimedia.org/wiki/File:Sunset_over_Trommekilen_from_Norrkila_6.jpg) |
