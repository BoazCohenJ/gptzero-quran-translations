# GPTZero 5.0 scores one English translation of the Quran far above four others on the same verses

Quran 64:1-12 scores 100% AI on GPTZero 5.0 in the Sahih International translation. The same verses in four other English translations score 1.8% or less.

![AI scores for Quran 64:1-12 in five English translations](data/same_verses.png)

That is one of the passages where the gap is largest. On 23 passages chosen without looking at any score, Sahih International usually scored highest, but only slightly, and nothing was labeled AI.

Read the [full paper](paper.md). It covers 4,060 scans of human writing, the comparison between translations, two windows of the Universal Declaration of Human Rights that score 2% and 100%, and the limits of all this.

The [update of 28 December](update.md) adds two tests to the paper: swapping a few words in the hot passages, and a full map of a second translation. The paper itself is unchanged.

## Check it yourself

You need Python 3 and a GPTZero account.

```
python data/rebuild_texts.py
```

This downloads five translations from tanzil.net, writes the 45 texts to `data/texts/` and checks each one against the checksum of the text that was scanned. Paste one file at a time into GPTZero and keep the line breaks. Scores can change when GPTZero updates its model.

- `data/matched_translations.csv` has 45 scans: nine passages in five translations. Eight passages come from our own search for high scores in Sahih International. The ninth, 64:1-12, is the example on GPTZero's public list of known false positives. `document_ai_score` is the API's `class_probabilities.ai`, and `mean_sentence_score` is the average `generated_prob` over the sentences.
- `data/declaration_windows.csv` has three windows of the Universal Declaration, taken from [the UN page as archived on 30 December 2019](http://web.archive.org/web/20191230174931/https://www.un.org/en/universal-declaration-human-rights/). Paragraphs and headings are separated by a blank line.
- `data/word_swaps.csv` (added 28 December) has the word-swap test: nine Sahih International passages and five AI-written texts, original and changed. `BASE` is the original and `BASE2` the same text scanned again. `SWAP3`, `SWAP6` and `SWAP12` have that share of words swapped (`s1` and `s2` are two random draws; three AI-written texts run out of table words before 12%, so their two `SWAP12` versions and `SWAPALL` are the same text), and `SWAPALL` has every word in the table swapped. `ORDER` is shuffled, `GOD` has "Allah" changed to "God", and `NOBR` has the square brackets removed (its `words_changed` counts bracket pairs). `data/swap_table.txt` has the 162 of the 178 word-list entries that occur in these texts, and `data/ai_texts.txt` has the AI-written texts. `data/word_swaps.png` is the chart.
- `data/yusuf_ali_windows.csv` (added 28 December) has the 20 warmest windows from a full map of the Yusuf Ali translation, and the same verses in the other four translations for the ten highest-scoring windows.
- `data/charts.py` draws `same_verses.png` and `own_passages.png` (needs matplotlib).

Some of the translations are still under copyright and tanzil.net allows only non-commercial use, so their text is not in this repo. The Hilali-Khan version of 3:17-25 lacks the last six words of verse 21, because of a stray line-break character in the source file.

## What is missing

Eight passages are withheld until all our bounty claims are settled, so most of the paper's other numbers can't be checked from this repo yet. Some of those claims are already decided, and one of the eight passages was never submitted. The remaining data and scripts will be added when everything is settled.

## Disclosure

I have a financial interest: I submitted seven passages from this study to GPTZero's paid bounty program, and I'm entering the paper for its monthly research prize. GPTZero sponsored the API plan. I directed the research closely, and AI assistants did much of the hands-on work. Details are in the [paper](paper.md#disclosure).
