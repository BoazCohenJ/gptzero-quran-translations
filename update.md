# Update to "GPTZero 5.0 scores one English translation of the Quran far above four others on the same verses"

Author: Boaz Cohen, independent researcher. 28 December 2026. Model tested: GPTZero API `2026-11-04-base` (shown as 5.0b).

This adds two tests to the [paper of 23 December](paper.md). It does not replace it: the paper's text, numbers and conclusions stand as published. The paper left two questions open, whether the exact words or the general style cause the high scores, and whether another translation has hot passages that a search of Sahih International alone would miss.

In short: small changes to the words lower most of the high scores, so these scores are very sensitive to the wording. That does not settle whether exact words or style cause them. A full map of the Yusuf Ali translation found nothing comparable to the hot passages of Sahih International.

The two tests took 415 requests (278,326 words) on 28 December, all answered by the same model version. None of them is in the paper's 4,060 scans or in any of its tables.

## Swapping words

The paper's matched control, the same verses in five translations, changes everything about the wording at once. This test changes a little at a time. I took the 12 Sahih International passages of that control and 64:1-12, and replaced single words from one fixed table of 178 one-word swaps, mostly near-synonyms ("punishment" to "penalty", "rivers" to "streams"). The table, the predictions and the script were fixed before any request was sent. The words to swap were drawn at random, twice for each share.

Swapped words can read oddly, and odd wording might lower any score. As a control I ran the same procedure on five texts written by Claude for this test: four essays on religious subjects and one imitation of a modern Quran translation.

The first five columns are the Quran passages. "Lower" and "higher" mean by more than 0.02 against the original.

| Version | Quran versions | Median score | Labeled AI | Lower | Higher | AI-written versions labeled AI |
|---|---|---|---|---|---|---|
| Original | 13 | 0.47 | 6 | | | 5 of 5 |
| 3% of words swapped | 26 | 0.24 | 7 | 21 | 2 | 10 of 10 |
| 6% | 26 | 0.18 | 4 | 24 | 1 | 10 of 10 |
| 12% | 26 | 0.06 | 1 | 23 | 1 | 10 of 10 |
| Every word in the table (13% to 20% in the Quran passages, 7% to 17% in the AI-written texts) | 13 | 0.04 | 0 | 13 | 0 | 5 of 5 |
| Shuffled order (verses, or sentences in the AI-written texts) | 26 | 0.35 | 8 | 19 | 4 | 10 of 10 |
| "Allah" changed to "God" | 13 | 0.29 | 5 | 9 | 1 | not run |
| Square brackets removed, words kept | 13 | 0.47 | 6 | 0 | 0 | not run |

![Scores before and after word swaps](figures/A5_word_swaps.png)

The figure shows the nine passages that are not withheld and do not overlap a withheld one. It leaves out four of the five that started above 0.9. The table covers all 13.

At 3%, about 10 words in a typical passage, the average of the two versions was below the original for all 13 passages (Wilcoxon signed-rank test, p = 0.0002). Some of the passages overlap and all were picked at peaks, so the p-value describes this set and is not a general test.

The main outcome fixed in advance was how many versions of the passages that started at 0.9 or more stayed at 0.5 or more. For the five such Quran passages it was 5 of 10 at 3%, 3 of 10 at 6% and 1 of 10 at 12%. For the AI-written texts it was 10 of 10 each time. No version of an AI-written text scored below 0.9999. Three of those texts run out of table words before 12% (at 7%, 8% and 11.7%), so for them both 12% versions and the every-word version are the same text.

The effect depends on which words change. In 64:1-12 one 3% version stayed at 1.00 and the other fell to 0.52, and one 12% version was still at 1.00. One 6% version of 2:1-16 rose from 0.46 to 1.00, and one 3% version of 24:55-61 rose from 0.40 to 0.56. I had predicted that shuffling the verses and changing "Allah" to "God" would do little in most passages. That was wrong: both lowered most scores, although all five passages that started above 0.9 were still labeled AI with "God". Scanning the original text twice gave the same score within 0.02.

This shows that the scores of these passages are very sensitive to small changes in wording and in verse order. It does not separate exact words from style, and it does not show that the detector has memorized the passages. The passages were cut where they peak, so most changes would be expected to lower them. If a passage sits on the steep part of the scale, a small change in style could lower it too. The AI-written texts cannot rule that out, because they are so far up the scale that a similar loss might not show.

## A full map of a second translation

The search behind the paper's matched control was one-sided, so I mapped Yusuf Ali in full the way I had mapped Sahih International: the whole book in requests of about 1,500 words, with each verse given the score of its hottest sentence. I chose Yusuf Ali before mapping it, because I believe it is among the most widely reproduced English translations. I already knew that it had scored low in the paper's control (0.014 at most, and 0.018 on 64:1-12), while Pickthall and Arberry had each reached about 0.2, so this was not the likeliest place to find hot passages. I then applied one rule to both maps, took the 20 warmest windows that do not overlap (330 to 490 words) and scanned each alone on the same day.

| | Sahih International | Yusuf Ali |
|---|---|---|
| Mean verse score in the map | 0.147 | 0.013 |
| Verses at 0.5 or above, of 6,236 | 323 | 2 |
| Median of the 20 warmest windows | 0.30 | 0.006 |
| Highest of the 20 | 1.00 | 0.28 |
| Windows at 0.1 or above | 15 | 2 |
| Labeled AI | 4 | 0 |

So Yusuf Ali has a few mildly warm places and, under this rule, nothing close to the hot passages of Sahih International. I also ran the control in reverse, scanning the ten Yusuf Ali windows with the highest scores in the other four translations. On the warmest, 4:55-63, Sahih International scored about the same (0.285 against 0.283). On the second, 6:44-53, Yusuf Ali scored 0.23 and the others 0.012 or less. Across the ten, Sahih International had a median of 0.045 and a maximum of 0.285, and none of the 40 scans was labeled AI. Eight of the ten were cold in Yusuf Ali too (0.031 or less). Sahih International was higher by more than 0.02 in five of the ten and Yusuf Ali in two. Pickthall reached 0.13 on 13:33-40.

The two maps were made 19 days apart, and the model version was not recorded for the first one. A map can also miss a hot passage: 64:1-12 scores 1.00 alone, but its verses averaged only 0.26 in the Sahih International map, too low for that top 20. The Yusuf Ali top 20 reached down to an average of 0.07. Pickthall, Hilali-Khan and Arberry have still not been mapped.

## How this fits the paper

The paper says it cannot separate exact words from style because it had no word-substitution test. The swaps show how much a few words can move these scores, but the cause remains open.

Ten days before my paper, eddiezhan published [Same Text, Different Verdicts](https://github.com/eddiezhan/gptzero-verdict-instability) (13 December 2026), which compares two English translations of the same text on GPTZero 5.0. Of 13 propositions from Euclid's *Elements*, two scored 1.00 in Joyce's translation and 0.04 and 0.02 in Heath's. The other 11 were labeled human in both. I had not found this report when I published, and the paper should have cited it. Its main point, that the same content can get opposite verdicts in two translations, came before mine.

Sugam Panthi's [earlier post](https://spanthi.com/blog/gptzero-human-writing/) tested three separate wording edits on one bank's earnings release, and all three left it at 1.0. Putting in the previous quarter's figures lowered it to 0.22, and small random changes to its figures to between 0.10 and 0.55. So that text was also sensitive to small changes, but in its numbers.

## Limitations

- The word swaps cover 13 passages, chosen because they were hot, and only five of them started above 0.9. The swaps came from one table.
- The AI-written control is five texts from one model, all at the top of the scale.
- A passage that is hot only in Pickthall, Hilali-Khan or Arberry would still not have been found.
- Four of the 13 passages are among those withheld in the paper, or overlap one, so they appear here only in the totals.

## Data

`word_swaps.csv` lists the word-swap scans for the nine passages that are not withheld and the five AI-written texts, with `ai_texts.txt`. `swap_table.txt` has the 162 of the 178 table entries that occur in these texts. The nine passages alone have medians of 0.45 for the originals and 0.19, 0.16 and 0.06 at 3%, 6% and 12%. `yusuf_ali_windows.csv` lists the 20 Yusuf Ali windows and the reverse control.

The original passages and the windows can be put together from the tanzil.net files and checked against the checksums. The swapped and shuffled texts cannot be rebuilt yet, because the script and the protocol name withheld passages. They will be released when all my claims are settled.

## Disclosure and use of AI tools

The paper's [disclosure](paper.md#disclosure) applies here too: I have submitted passages from this work to GPTZero's paid bounty program, and GPTZero sponsors the API plan. It had no part in the design, the analysis or the text. I directed the research. Anthropic's Claude wrote the scripts, the swap table and the five AI-written texts, ran the scans and drafted this update. Any errors are mine.
