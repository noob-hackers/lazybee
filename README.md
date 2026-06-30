<p align="center">
<a href="https://bit.ly/338z4Gu"><img title="Made in INDIA" src="https://img.shields.io/badge/MADE%20IN-INDIA-SCRIPT?colorA=%23ff8100&colorB=%23017e40&colorC=%23ff0000&style=for-the-badge"></a>
</p>
<p align="center">
<a href="https://bit.ly/338z4Gu"><img title="Made in INDIA" src="https://img.shields.io/badge/Tool-Lazybee-green.svg"></a>
<a href="https://bit.ly/338z4Gu"><img title="Version" src="https://img.shields.io/badge/Version-2.0-green.svg?style=flat-square"></a>
<a href="https://bit.ly/338z4Gu"><img title="Maintainence" src="https://img.shields.io/badge/Maintained%3F-yes-green.svg"></a>
<a href="https://bit.ly/338z4Gu"><img title="Python" src="https://img.shields.io/badge/Python-3.8+-blue?logo=python"></a>
</p>
<p align="center">
<a href="https://bit.ly/338z4Gu"><img title="Hacklock" src="https://user-images.githubusercontent.com/49580304/96669639-7a78ac80-1312-11eb-8bf0-be55417207ea.jpg"></a>
</p>
<p align="center">
<a href="https://github.com/noob-hackers"><img title="Github" src="https://img.shields.io/badge/noob-hackers-brightgreen?style=for-the-badge&logo=github"></a>
<a href="https://rebrand.ly/noobhackers"><img title="YouTube" src="https://img.shields.io/badge/YouTube-Noob Hackers-red?style=for-the-badge&logo=Youtube"></a>
</p>
<p align="center">
<a href="https://github.com/noob-hackers"><img title="Language" src="https://img.shields.io/badge/Made%20with-Python-1f425f.svg?v=103"></a>
<a href="https://github.com/noob-hackers"><img title="Followers" src="https://img.shields.io/github/followers/noob-hackers?color=blue&style=flat-square"></a>
<a href="https://github.com/noob-hackers"><img title="Stars" src="https://img.shields.io/github/stars/noob-hackers/lazybee?color=red&style=flat-square"></a>
<a href="https://github.com/noob-hackers"><img title="Forks" src="https://img.shields.io/github/forks/noob-hackers/lazybee?color=red&style=flat-square"></a>
<a href="https://github.com/noob-hackers"><img title="Watching" src="https://img.shields.io/github/watchers/noob-hackers/lazybee?label=Watchers&color=blue&style=flat-square"></a>
<a href="https://github.com/noob-hackers"><img title="Licence" src="https://img.shields.io/badge/License-MIT-blue.svg"></a>
</p>

## ABOUT TOOL :

LazyBee is a **Python 3** wordlist generator for brute-force attacks. It uses `itertools.product` for high-speed generation, supports multiple character sets, and includes a progress bar. Works on Termux, Linux, and Windows.

<p align="center"><a href="https://rebrand.ly/noobhacktube"><img title="Noob Hackers" src="https://user-images.githubusercontent.com/49580304/117566254-31801e00-b0d3-11eb-860d-5601b1adccb8.jpg"></a>
</p>

## AVAILABLE ON :

* Termux
* Linux
* Windows

### TESTED ON :

* Termux
* Kali Linux
* Ubuntu
* Windows 10/11

### REQUIREMENTS :
* Python 3.8+
* pip
* 400 MB storage (for large wordlists)

## FEATURES :
* [+] Python 3 + itertools.product — **10-100x faster** than v1
* [+] Multiple built-in character sets
* [+] Custom character set support
* [+] Real-time progress bar (with `tqdm`)
* [+] Time and file size estimation
* [+] Clean CLI with argparse

## INSTALLATION [Termux] :

* `apt-get update -y`
* `apt-get upgrade -y`
* `pkg install python -y`
* `pip install tqdm` (optional — enables progress bar)
* `git clone https://github.com/noob-hackers/lazybee`
* `cd lazybee`
* `python3 lazybee.py --help`

## USAGE :

### Basic — 4-character wordlist (lowercase + digits):
```bash
python3 lazybee.py -l 4 -o wordlist.txt
```

### Number-only (PIN generator):
```bash
python3 lazybee.py -l 6 -c digits -o pins.txt
```

### Custom character set:
```bash
python3 lazybee.py -l 8 -c "abc123!@" -o custom.txt
```

### All options:
```bash
python3 lazybee.py -l <length> -o <output> -c <charset> [--no-progress]
```

| Option | Description |
|--------|-------------|
| `-l, --length` | Length of each word (required) |
| `-o, --output` | Output file (default: wordlist.txt) |
| `-c, --charset` | `all`, `lowercase`, `uppercase`, `digits`, `lower-digits`, `upper-digits`, `alphanumeric`, or a custom string |
| `--no-progress` | Disable progress bar |

### Built-in charsets:

| Charset | Characters |
|---------|------------|
| `all` | `a-z`, `A-Z`, `0-9`, `!@#$%^&*` |
| `lowercase` | `a-z` |
| `uppercase` | `A-Z` |
| `digits` | `0-9` |
| `lower-digits` | `a-z` + `0-9` |
| `upper-digits` | `A-Z` + `0-9` |
| `alphanumeric` | `a-z` + `A-Z` + `0-9` |

## SCREEN SHOTS [Termux]

<br>
<p align="center">
<img width="50%" src="https://user-images.githubusercontent.com/49580304/96669666-86646e80-1312-11eb-9b72-09dcf6c9f984.jpg"/>
<img width="45%" src="https://user-images.githubusercontent.com/49580304/96669663-85334180-1312-11eb-819f-0fd2db2c4cb0.jpg"/>
</p>

## WATCH VIDEO [Termux]

[![des](https://user-images.githubusercontent.com/49580304/96466915-3c2ea080-11df-11eb-8328-100ca165c12c.jpg)](https://rebrand.ly/rcentvideo)

## CONNECT WITH US :

[![Messenger](https://img.shields.io/badge/Chat-Messenger-blue?style=for-the-badge&logo=messenger)](https://rebrand.ly/fbmsnger)
<a href="https://rebrand.ly/githubprof"><img title="Github" src="https://img.shields.io/badge/noob-hackers-brightgreen?style=for-the-badge&logo=github"></a>
[![Instagram](https://img.shields.io/badge/INSTAGRAM-FOLLOW-red?style=for-the-badge&logo=instagram)](https://rebrand.ly/insgrm)
[![Instagram](https://img.shields.io/badge/WEBSITE-VISIT-yellow?style=for-the-badge&logo=blogger)](https://rebrand.ly/noobwebs)
[![Instagram](https://img.shields.io/badge/LINKEDIN-CONNECT-red?style=for-the-badge&logo=linkedin)](https://rebrand.ly/linkedinprof)
[![Instagram](https://img.shields.io/badge/FACEBOOK-LIKE-red?style=for-the-badge&logo=facebook)](https://rebrand.ly/fsbpage)
[![Instagram](https://img.shields.io/badge/TELEGRAM-CHANNEL-red?style=for-the-badge&logo=telegram)](https://rebrand.ly/telegramchnl)
[![Instagram](https://img.shields.io/badge/WHATSAPP-JOINGROUP-red?style=for-the-badge&logo=whatsapp)](https://rebrand.ly/hckrgroups)
[![Instagram](https://img.shields.io/badge/DISCUSSION-FORUM-blue?style=for-the-badge&logo=forum)](https://rebrand.ly/nhforums)
<a href="https://rebrand.ly/noobhackers"><img title="YouTube" src="https://img.shields.io/badge/YouTube-Noob Hackers-red?style=for-the-badge&logo=Youtube"></a>

## BUY ME A COFFEE :

<p align="center">
<a href="https://rebrand.ly/BuyCoffee"><img title="Noob Hackers" src="https://camo.githubusercontent.com/ae8af018f80649f3d379eb23dbf59acceaffa24e/68747470733a2f2f6c69626572617061792e636f6d2f6173736574732f776964676574732f646f6e6174652e737667"></a>
</p>

## WARNING :
***This tool is only for educational purpose. If you use this tool for other purposes except education we will not be responsible in such cases.**
