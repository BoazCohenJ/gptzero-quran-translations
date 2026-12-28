# Update to "GPTZero 5.0 scores one English translation of the Quran far above four others on the same verses"

Author: Boaz Cohen, independent researcher. 28 December 2026. Model tested: GPTZero API `2026-11-04-base` (shown as 5.0b).

This adds two tests to the [paper of 23 December](paper.md). It does not replace it: the paper's text, numbers and conclusions stand as published. The paper left two questions open, whether the exact words or the general style cause the high scores, and whether another translation has hot passages that a search of Sahih International alone would miss.

In short: small word changes lower most of the high scores, so exact wording matters a great deal. A full map of the Yusuf Ali translation found nothing comparable to the hot passages of Sahih International.

The two tests took 415 requests (278,326 words) on 28 December, all answered by the same model version. None of them is in the paper's 4,060 scans or in any of its tables.

## Swapping words

The paper's matched control, the same verses in five translations, changes everything about the wording at once. This test changes a little at a time. We took the 12 Sahih International passages of that control and 64:1-12, and replaced single words from one fixed table of 178 one-word swaps, mostly near-synonyms ("punishment" to "penalty", "rivers" to "streams"). The table, the predictions and the script were fixed before any request was sent. The words to swap were drawn at random, twice for each share.

Swapped words can read oddly, and odd wording might lower any score. As a control we ran the same procedure on five texts written by Claude for this test: four essays on religious subjects and one imitation of a modern Quran translation.

| Version | Quran versions | Median score | Labeled AI | Lower than the original by more than 0.02 | AI-written versions labeled AI |
|---|---|---|---|---|---|
| Original | 13 | 0.47 | 6 | | 5 of 5 |
| 3% of words swapped | 26 | 0.24 | 7 | 21 | 10 of 10 |
| 6% | 26 | 0.18 | 4 | 24 | 10 of 10 |
| 12% | 26 | 0.06 | 1 | 23 | 10 of 10 |
| Every word in the table (14% to 20%) | 13 | 0.04 | 0 | 13 | 5 of 5 |
| Same verses, shuffled order | 26 | 0.35 | 8 | 19 | 10 of 10 |
| "Allah" changed to "God" | 13 | 0.29 | 5 | 9 | not run |
| Square brackets removed, words kept | 13 | 0.47 | 6 | 0 | not run |

![Scores before and after word swaps](figures/A5_word_swaps.png)

At 3%, about 11 words in a passage of 350, the average of the two versions was below the original for all 13 passages (Wilcoxon signed-rank test, p = 0.0002). The five passages that started above 0.9 fell to a median of 0.51 at 3% and 0.06 at 12%. No version of an AI-written text scored below 0.9999. Two of those texts use few words from the table, so their 12% versions have only 7% and 8% swapped.

The effect depends on which words change. In 64:1-12 one 3% version stayed at 1.00 and the other fell to 0.53, and one 12% version was still at 1.00. One 6% version of 2:1-16 rose from 0.46 to 1.00. We had predicted that shuffling the verses and changing "Allah" to "God" would do little in most passages. That was wrong: both lowered most scores. Scanning the original text twice gave the same score within 0.02.

This says the high scores need more than the general style, since a passage with 3% of its words swapped keeps nearly all of its style. It does not show that the detector has memorized the passages. The passages were cut where they peak, so most changes would be expected to lower them. The AI-written texts are far up the scale and have more room before a drop shows. The passages may simply sit close to a threshold that the AI-written texts are far above.

## A full map of a second translation

The search behind the paper's matched control was one-sided, so we mapped Yusuf Ali in full the way we had mapped Sahih International: the whole book in requests of about 1,500 words, with each verse given the score of its hottest sentence. We chose Yusuf Ali before seeing any map, because we believe it is among the most widely reproduced English translations. We then applied one rule to both maps, took the 20 warmest windows that do not overlap (330 to 490 words) and scanned each alone on the same day.

| | Sahih International | Yusuf Ali |
|---|---|---|
| Mean verse score in the map | 0.147 | 0.013 |
| Verses at 0.5 or above, of 6,236 | 323 | 2 |
| Median of the 20 warmest windows | 0.30 | 0.006 |
| Highest of the 20 | 1.00 | 0.28 |
| Windows at 0.1 or above | 15 | 2 |
| Labeled AI | 4 | 0 |

So Yusuf Ali has a few mildly warm places and, under this rule, nothing close to the hot passages of Sahih International. We also ran the control in reverse, scanning the ten Yusuf Ali windows with the highest scores in the other four translations. On the warmest, 4:55-63, Sahih International scored about the same (0.285 against 0.283). On the second, 6:44-53, Yusuf Ali scored 0.23 and the others 0.01 or less. Across the ten, Sahih International had a median of 0.045 and a maximum of 0.285, and none of the 40 scans was labeled AI. Even on verses picked for Yusuf Ali, Sahih International scored higher in six of the ten.

The two maps were made 19 days apart. Pickthall, Hilali-Khan and Arberry have still not been mapped.

## How this fits the paper

The paper says it cannot separate exact words from style because it had no word-substitution test. The swaps show that the exact wording matters a great deal for the high scores. Style may still play a part, and the cause remains open.

Sugam Panthi's [earlier post](https://spanthi.com/blog/gptzero-human-writing/) found that three small wording edits left a bank's earnings release at 1.0, while random swaps of 3% lowered most of our passages. Our swaps changed more words, and one release is a small sample.

## Limitations

- The word swaps cover 13 passages, chosen because they were hot, and only five of them started above 0.9. The swaps came from one table.
- The AI-written control is five texts from one model, all at the top of the scale.
- A passage that is hot only in Pickthall, Hilali-Khan or Arberry would still not have been found.
- Four of the 13 passages are among those withheld in the paper, or overlap one, so they appear here only in the totals.

## Data

`word_swaps.csv` lists the word-swap scans for the nine passages that are not withheld and the five AI-written texts, with `swap_table.txt` and `ai_texts.txt`. `yusuf_ali_windows.csv` lists the 20 Yusuf Ali windows and the reverse control.

## Disclosure and use of AI tools

The paper's [disclosure](paper.md#disclosure) applies here too: I have submitted passages from this work to GPTZero's paid bounty program, and GPTZero sponsors the API plan. It had no part in the design, the analysis or the text. I directed the research. Anthropic's Claude wrote the scripts, the swap table and the five AI-written texts, ran the scans and drafted this update. Any errors are mine.
