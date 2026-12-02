# Cutest Kitten Picture Showdown — Entry 1

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/bounty/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115) bounty on make.fun.

## The picture

A tiny ginger kitten tucked inside a soft knitted slipper — only its face and
one small paw poking out — in warm lamplight, shallow depth of field, cozy
and instantly endearing. The image was AI-generated for this entry and ships
in this repository as `kitten.png`.

## How it works

`main.py` (Python 3, standard library only) validates `kitten.png` against
the bounty gate — a whole PNG, at most 1 MiB, at most 1024x1024 px — and
writes it to `/output/entry.png`. It reads nothing from outside this
repository and needs no network access.

```sh
python3 main.py
```
