# BoProfit Pocket

A profit calculator for small shops and market traders. Type what you paid and what you sell for, and see what you keep.

It works offline, on old and cheap phones, in 17 languages: English, Kiswahili, Français, Português, Español, العربية, हिन्दी, বাংলা, اردو, Bahasa Indonesia, Filipino, Tiếng Việt, Türkçe, 中文, 日本語, 한국어, ไทย. The Android, .deb and KaiOS packages have the first 13.

Open it now: **https://boprofit.com/pocket**

![English, Swahili and Arabic screens](docs/screens.png)

## What it shows

- what you keep on one item, and the margin
- profit of the day after rent, wages and power
- how many sales a day cover the daily costs
- what is left after a 10% discount
- your last 30 saved days, stored only on your device

## Get it

| Device | File |
|---|---|
| Android 4.1 and newer | [boprofit-pocket.apk](dist/boprofit-pocket.apk), about 30 KB, no permissions, cannot go online |
| Debian, Ubuntu, Mint, Raspberry Pi OS | [boprofit-pocket.deb](dist/boprofit-pocket.deb) |
| Terminal: Linux, macOS, Termux | [boprofit-pocket.sh](dist/boprofit-pocket.sh) |
| Any browser, USB stick | [boprofit-pocket.html](dist/boprofit-pocket.html), one file |
| KaiOS 2.5 (sideload) | [boprofit-pocket-kaios.zip](dist/boprofit-pocket-kaios.zip) |
| F-Droid, Droid-ify, Neo Store | our repository: `https://boprofit.com/fdroid/repo` |
| Homebrew | `brew install tutiskes/tap/boprofit-pocket` |
| Windows, Scoop | `scoop bucket add boprofit https://github.com/tutiskes/scoop-bucket`, then `scoop install boprofit/boprofit-pocket` |
| iPhone, BlackBerry, others | the web page above |

```
$ sh boprofit-pocket.sh 250 20 450 18 1500
You keep on one: 180.00
Margin: 40.0%
Profit today: 1740.00
Sell at least 9 a day to cover your daily costs.
With a 10% discount you keep 135.00 on one.
```

The order is: cost of one, other cost for one, selling price, sold today, daily costs.

## Posters

The folder `posters` has an A4 page with a worked example and a QR code in English, Swahili, French, Portuguese, Spanish, Hindi, Arabic, Bangla and Indonesian. Print it for a shop, a market or a classroom.

## What has been tested

The web page and the one-file version were tested in Chromium at 240, 320 and 360 pixels, including Arabic, Hindi and Persian digits. The .deb and the script were tested on Ubuntu. The Android and KaiOS packages have not been tried on real phones yet. If you try one, please open an issue with the phone model.

## Build

`python3 src/gen.py` writes the pages to `out/` (needs Pillow for the icon). All texts are in `src/t.py`.

## Help with a language

The translations were made with AI and nobody has proofread them yet. If a sentence sounds wrong, change it in `src/t.py` or open an issue. New languages are welcome.

## About

Made by [BoProfit](https://boprofit.com), a small maker of business tools in Lithuania, with the help of AI. MIT licence. Schools, market associations and phone shops may copy and preinstall it without asking. General information, not financial advice.
