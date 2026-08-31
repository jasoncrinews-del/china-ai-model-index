# China AI Model Index

A **source-linked** index of 69 Chinese AI model releases from 21 labs.
Every field carries the URLs it was built from and the date a human last checked it.

Mirrors [latenteast.com/data](https://latenteast.com/data) — refreshed daily by
[a workflow](.github/workflows/refresh.yml), so this repo is a live mirror, not a
snapshot that quietly rots.

| | |
| --- | --- |
| Releases | **69** |
| Labs | **21** |
| Open-weight releases | **48** |
| Distinct source URLs | **181** |
| Snapshot | **2026-08-24** |
| Licence | **CC-BY-4.0** |
| Hugging Face mirror | [JasonSG8848/china-ai-model-index](https://huggingface.co/datasets/JasonSG8848/china-ai-model-index) |

## Files

| Path | |
| --- | --- |
| [`data/china_ai_models.csv`](data/china_ai_models.csv) | Flat table, one row per release |
| [`data/china_ai_models.json`](data/china_ai_models.json) | Nested records with full source objects |
| [`scripts/refresh.py`](scripts/refresh.py) | Pull the current snapshot yourself — no credentials |

```bash
python3 scripts/refresh.py     # stdlib only, no dependencies
```

## Why this exists

Specs for Chinese models are published in Chinese, scattered across model cards,
WeChat posts, technical reports and provider docs — and they change. The English
aggregations mostly copy each other, carry no sources, and go stale without saying so.

This index takes the opposite position on three things:

**1. Every field is traceable.** Each record lists the source URLs it was built from
(181 distinct sources across 69 releases).

**2. Unknown stays blank.** Fields a lab has not published are empty, never estimated.
`parameterActive` is blank for 38 of 69 records because those
labs have not disclosed it — that absence is itself information, and filling it with a
guess would destroy it.

**3. Every record is dated.** `lastVerifiedAt` says when a human last checked the record
against its sources, so a stale record is visibly stale rather than confidently wrong.

## Fields

| Column | Description |
| --- | --- |
| `name` | Release name as the lab publishes it |
| `url` | Canonical page for the release |
| `family` / `familyUrl` | Model family it belongs to |
| `lab` / `labUrl` | Organisation that published it |
| `releaseDate` | Public release or announcement date |
| `status` | `announced` · `preview` · `active` · `deprecated` |
| `modalities` | Pipe-separated, e.g. `text \| image` |
| `accessType` | `open-weights` · `api` · `both` |
| `license` | Licence as published (SPDX id where one applies) |
| `parameterTotal` / `parameterActive` | As published, with unit — `671B`, `2.8T` |
| `contextWindow` / `maxOutputTokens` | As published, with unit — `128K`, `1M` |
| `lowestInputPricePerMillion` / `priceCurrency` | Lowest published input price per million tokens |
| `lastVerifiedAt` | When the record was last checked against its sources |
| `sourcePublishers` / `sourceUrls` | Pipe-separated originals |

Pipe (` | `) separates repeated values because several fields legitimately contain commas.

## Coverage

01.AI, Alibaba, Ant Group, Baichuan AI, Baidu, ByteDance, DeepSeek, Huawei, Kuaishou, Meituan, MiniMax, ModelBest, Moonshot AI, SenseTime, Shanghai AI Laboratory, Shengshu Technology, StepFun, Tencent, Xiaomi, Zhipu AI, iFlytek

## Field completeness

Blank means the lab has not published the value.

| Field | Populated |
| --- | ---: |
| `releaseDate` | 69 / 69 |\n| `license` | 67 / 69 |\n| `contextWindow` | 50 / 69 |\n| `parameterTotal` | 49 / 69 |\n| `parameterActive` | 31 / 69 |\n| `maxOutputTokens` | 7 / 69 |\n| `lowestInputPricePerMillion` | 22 / 69 |

## Licence

The compiled dataset is released under
[CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/) — copy, redistribute, adapt
and build on it, including commercially, with attribution.

The licence covers this compilation. Rights in the original sources remain with their
publishers.

```
The Latent East. China AI Model Dataset (snapshot 2026-08-24).
https://latenteast.com/data. Licensed under CC-BY-4.0.
```

## Corrections

A wrong or stale value is a bug — open an issue here or use
[latenteast.com/contact](https://latenteast.com/contact). Corrections are applied to the
source records and propagate to the site, the API and this mirror together.

## Maintained by

[The Latent East](https://latenteast.com) — independent English-language reporting on
China's AI industry, decoded from Chinese-language primary sources.
