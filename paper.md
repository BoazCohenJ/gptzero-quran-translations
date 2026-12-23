# Human text that GPTZero 5.0 calls AI is tied to one exact wording

Author: Boaz Cohen, independent researcher. 23 December 2026. Model tested: GPTZero API `2026-11-04-base` (shown as 5.0b). All numbers were recomputed offline from cached API responses.

The author has a financial interest: passages from this study were submitted to GPTZero's paid bounty program, and GPTZero sponsored the API plan used here. AI assistants did much of the work. Both are described under Disclosure and Use of AI tools.

## Summary

We scanned 4,060 distinct human-written passages (1.58 million words, nearly all dated 2020 or earlier) on GPTZero 5.0, one document per request. The median document score is 0.00004 and 92.5% of scans score below 0.1. The 305 scans at 0.1 or above collapse to 48 distinct passages once overlapping windows are merged, and they sit in a handful of texts: two scripture translations, one software license, and a few finance, statistical, regulatory and policy documents.

The new result is a matched control. On 12 passages where one English Quran translation (Sahih International) scored between 0.30 and 1.00, the same verses in four other translations scored a median of 0.002, with 45 of 48 scans below 0.05 and none above 0.21. The 12 were picked as the hottest windows of that translation and some overlap, so they amount to 10 or 11 independent passages, and we searched for heat only in that one translation.

We then repeated the comparison on a passage we did not pick: the Quran example on GPTZero's public list of known false positives, which someone else found. Sahih International scored 1.00 on it and the other four translations scored 0.018 or less.

The King James Bible shows the same thing on a smaller scale: one passage scores 0.17 in the KJV and 0.001 or less in three modern translations. Content, register and fame are held constant in these comparisons and only the wording changes, so the wording is what the detector reacts to.

Which window of a text gets scanned matters as much as which text it is. Two 320-word windows of the Universal Declaration of Human Rights, sharing 189 words in a row, scored 0.02 and 1.00.

We also report how the score scale behaves. Sentence scores run about ten times higher than the document score, and a document is called AI only when its mean sentence score passes roughly 0.77. Packing several documents into one request creates sentence heat that the documents do not have alone. The model version is on record for 1,686 of the 4,060 scans; the rest are attributed to this model by date.

Most of the broader picture confirms earlier work, as the next section sets out.

## Prior work

In July 2023 [Ars Technica](https://arstechnica.com/information-technology/2023/07/why-ai-detectors-think-the-us-constitution-was-written-by-ai/) reported that GPTZero, in its version of the time, called a section of the US Constitution AI-written, and that another detector, ZeroGPT, flagged a passage of Genesis. In October 2024 [Decrypt](https://decrypt.co/286121/ai-detectors-fail-reliability-risks) reported that ZeroGPT called the Declaration of Independence 98% AI, while GPTZero rated it 89% likely to be human. The usual explanation is low perplexity: language models have seen these texts so often that they find them predictable.

Sugam Panthi's ["Which Human Writing Does GPTZero 5.0 Call AI?"](https://spanthi.com/blog/gptzero-human-writing/) (blog post 24 November 2026, alphaXiv 26 November) predates this write-up and covers the same model. He ran 500 scans and found heat only in financial releases. He showed that a hot passage is one window of about 300 to 340 words, that no score fell between 0.663 and 0.9999, and that swapping the figures in a hot release cooled it while swapping the wording did not. He did not test scripture, licenses or translations.

GPTZero keeps a [public list of known false-positive patterns](https://docs.superhuman.com/d/Known-bounty-cases_dfrgBSA4zO5/GPTZero-known-bounties_suTxgvQ0). We read it on 9, 12, 19 and 23 December 2026. The version of 22 December has 16 patterns: financial reports and SEC filings, patents, repeated passages, statutory definitions, Western religious text, legal agreements and decisions, Euclid, methods sections, sports recaps, Eastern religious translations, weather bulletins, pharmaceutical indications, Middle Eastern religious translations, software licenses, animal breeding standards and international treaties. The example for Middle Eastern religious translations is Quran 64:1-12, and the example for treaties is a passage of the Universal Declaration of Human Rights. The software license example is a scan we submitted ourselves, so it is not independent evidence. An earlier version of the list also named the KJV, ASV, ERV and JPS Bibles. "Scripture, licenses and legal text can score as AI" is therefore known to GPTZero and is not our finding. The list groups cases by type of text and does not say that the translation decides the score.

What we add is narrower: the same-verses, different-translation control; a repeat of that control on a passage found by someone else; a pair of windows from one famous document, one cold and one hot; an offline description of the score scale on a larger sample; and a warning about packed scans.

## Data and method

Every scan is a POST to `/v2/predict/text` with one text as `document`. We keep the document-level `class_probabilities.ai` and the per-sentence `generated_prob`. Texts come from a dated source (a Wayback snapshot, a dated publication page or a pre-2021 edition), in their original order and with no wording changed. Most of the collection scripts for web pages and books dropped headings and short paragraphs, with cut-offs from about 4 to 40 words, so many of those texts are not complete consecutive passages. The Quran and King James texts were built from verse files and are complete, with one exception: a stray line-break character cut the last six words of verse 3:21 from one Hilali-Khan control text. The median length is 349 words; 3,773 scans are 300 to 499 words and 192 are 750 words or more.

The logs hold 5,242 rows. These are the scans made up to 19 December. We excluded three texts (six log rows) answered by a different model (`2026-11-25-multilingual`) and merged rows with an identical text string, which leaves 4,060 distinct scans. Where a text was scanned more than once we keep the scan that has a full cached response; for six Sahih International passages that is a same-night re-scan, which differs from the first scan by at most 0.02. Full API responses with every sentence score survive for 1,686 of them; for the rest we have the document score and the highest and mean sentence score.

Log lines do not record the model version, so it is proven only for those 1,686 scans. That covers 70 of the 124 scans at 0.3 or above and 20 of the 43 at 0.5 or above. Fourteen source groups, among them the two sets of predictable windows and every agent-collected group, have no recorded version at all. For these we rely on the run dates. The three responses from the other model were all for Latin or French texts, which suggests it is chosen by language and not by date, but we cannot prove that every unrecorded English scan was answered by `2026-11-04-base`.

Many scans are overlapping windows of one passage, because we searched around anything warm. To avoid counting those as independent we grouped scans that share at least half of the shorter text's 8-word sequences. That gives 3,174 clusters, and we report cluster counts next to scan counts. The grouping also merges different documents that reproduce the same standard text, so 17 clusters span two source groups and the per-group cluster counts below add up to slightly more than 3,174.

Eight scans were added on 23 December and are reported separately. None of them is in the 4,060 or in any count, table or figure based on it, apart from the right-hand column of the translation figure. Five are the external Quran passage in five translations and three are windows of the Universal Declaration. All eight were answered by `2026-11-04-base`.

Two other kinds of request are kept apart from these counts: 183 book-length heat-map scans (six KJV books and one full Quran translation, about 300,000 words), used only to find warm regions, and 38 early requests that packed 112 short documents together.

The sample is not random. About 2,270 scans come from groups where nobody was following heat: windows chosen without looking at any score first (a stratified Project Gutenberg sweep, PubMed Central, pages from an April 2019 web crawl, contracts, bill summaries, policy prose, hadith and others) and two agent genre probes that stayed cold. The remaining 1,790 or so come from texts where we or a search agent were hunting for heat, or from agent collections that mix both. Nothing here estimates GPTZero's false-positive rate.

For publication, seven collection folders are merged into two broader groups ("finance, governance and statistical documents" and "essays, style guides and website policy pages") so that no group can be narrowed to one withheld passage.

Eight passages are withheld. We submitted seven of them to GPTZero's bounty program, where some are still undecided, and the eighth is a hit we did not submit. They appear below only in aggregate. We give no location for them and no exact score; where a number is needed it is rounded or replaced by "above 0.75".

## Results

### Score distribution

![Histogram of document scores](figures/A1_score_histogram.png)

| Document score | Scans | Clusters (highest scan) | Scans outside the heat-hunted groups |
|---|---|---|---|
| below 0.001 | 2,967 | 2,762 | 2,130 |
| 0.001 to 0.01 | 390 | 258 | 111 |
| 0.01 to 0.03 | 162 | 56 | 16 |
| 0.03 to 0.1 | 236 | 50 | 10 |
| 0.1 to 0.3 | 181 | 23 | 3 |
| 0.3 to 0.5 | 81 | 11 | 0 |
| 0.5 to 0.663 | 22 | 5 | 0 |
| 0.663 to 0.9999 | 5 | 2 | 0 |
| 0.9999 and above | 16 | 7 | 0 |
| Total | 4,060 | 3,174 | 2,270 |

Half of all scans score below 0.00004 and three quarters below 0.0015. Outside the groups where we hunted for heat, 3 of 2,270 scans reach 0.1 and none reaches 0.3. The warm tail is produced by where we looked: 43 scans reach 0.5, and they come from 14 clusters.

The top of the scale is nearly two-valued, as Panthi found. Sixteen scans are at 0.9999 or above and 22 lie between 0.5 and 0.663. His empty band is not completely empty in our data: five scans, from three passages, fall between 0.663 and 0.9999. All five are cuts of withheld passages, so we give no values. Among the 3,810 scans that do not overlap any withheld passage, none falls in the band, two are at 0.9999 or above (one of them a window whose score is inflated by PDF-extraction junk, see the methods note) and eleven are between 0.5 and 0.663. So the gap holds for almost everything, and the exceptions are few and all 300 to 400 words long.

The API's class label follows the score with a little overlap: scans labeled `human` go up to 0.499, scans labeled `ai` start at 0.446, and four scans are labeled `mixed` (0.27 to 0.49).

### Where the warm scans are

![Scores by source group](figures/A4_scores_by_group.png)

"Max" is the highest document score among the group's scans that do not overlap a withheld passage. Groups that contain any scan at 0.75 or above show "above 0.75" instead of a number. The figure leaves out the scans that overlap a withheld passage, and the license group.

| Group | Scans | Clusters | Max | At or above 0.1 | At or above 0.5 |
|---|---|---|---|---|---|
| Project Gutenberg, stratified sweep | 620 | 610 | 0.074 | 0 | 0 |
| Web pages (2019 crawl), predictable to a language model, picked by hand | 418 | 418 | 0.041 | 0 | 0 |
| Web pages (2019 crawl), random and product pages | 152 | 152 | 0.000 | 0 | 0 |
| PubMed Central introductions and discussions | 207 | 207 | 0.043 | 0 | 0 |
| Corporate codes of ethics (EDGAR EX-14), predictable to a language model, picked by hand | 234 | 213 | 0.123 | 1 | 0 |
| Philosophy and reference canon | 154 | 152 | 0.072 | 0 | 0 |
| Web genres, policy prose, bill summaries, prescriptive pages, STEM explainers | 205 | 188 | 0.033 | 0 | 0 |
| Narrative and recap pages | 166 | 162 | 0.133 | 1 | 0 |
| Hadith in English | 60 | 60 | 0.004 | 0 | 0 |
| Commercial contracts (CUAD) | 40 | 39 | 0.139 | 1 | 0 |
| Openings of 14 famous novels | 14 | 14 | 0.023 | 0 | 0 |
| Other licenses and site boilerplate | 25 | 22 | 0.034 | 0 | 0 |
| Small probes (speeches, founding documents, court opinions, ethics codes, other Bible versions) | 74 | 56 | 0.092 | 1 | 0 |
| Book of Mormon | 57 | 56 | 0.197 | 1 | 0 |
| Quran, four translations other than Sahih International | 143 | 140 | 0.209 | 2 | 0 |
| Medical and health documents; charters of international bodies | 173 | 122 | 0.605 | 9 | 1 |
| Essays, manifestos, style guides and website policy pages | 302 | 168 | above 0.75 | 7 | 1 |
| Finance, corporate-governance and statistical documents | 429 | 230 | above 0.75 | 44 | 10 |
| Reference and regulatory texts | 176 | 88 | above 0.75 | 63 | 11 |
| Quran, Sahih International (mostly chosen from a heat map) | 118 | 47 | above 0.75 | 70 | 11 |
| King James Bible (mostly chosen from a heat map) | 272 | 45 | above 0.75 | 88 | 7 |
| One software license, 21 spans | 21 | 1 | above 0.75 | 17 | 2 |

In the warm groups, heat stays local. In the finance, governance and statistics group, every scan at 0.5 or above that does not overlap a withheld passage is a window of one professional code of conduct reproduced inside fund documents. In the medical group it is the preamble of one international organization's constitution. Around the one hot page in the essays and policy group, 64 sliding windows over the rest of the page and 50 opening windows of 19 comparable pages all scored under 0.03. Every KJV span of 750 words or more scored 0.155 or less (11 scans), including spans that contain a much hotter 300-word window. This agrees with Panthi's knife edge. For Matthew 10 in the KJV, verses 1 to 17 scored 0.21, verses 2 to 17 scored 0.32, and verses 1 to 16 and 1 to 18 both scored 0.11.

### The matched-translation control

![Same verses in five translations](figures/A3_matched_translations.png)

On 12 December we took the 11 hottest Sahih International windows of about 330 words that we had at the time (0.30 to 1.00), plus one longer passage of about 790 words, and scanned exactly the same verses in Yusuf Ali (1934), Pickthall (1930), Hilali-Khan (1996) and Arberry (1955), all from tanzil.net. The median Sahih International score of the 12 is 0.47. The figure shows the eight passages that are not withheld and do not overlap a withheld one. The table covers all 12.

Three things about this selection should be kept in mind. The 12 are not 12 independent passages: three of them come from one stretch of the same chapter and overlap, so the control covers 10 or 11 separate passages. One other long window of the translation that was warm at the time (787 words, 0.39) was not matched. And the search was one-sided: the full-book heat map and the follow-up windows were run on Sahih International only. The other four translations have 143 scans in all, 48 of them on these verses and the rest on evenly spaced windows, so we cannot say that those translations have no hot passages of their own somewhere else.

| Translation | Scans | Median | Max | Below 0.05 |
|---|---|---|---|---|
| Sahih International (1997) | 12 | 0.47 | 1.00 | 0 |
| Yusuf Ali | 12 | 0.001 | 0.014 | 12 |
| Pickthall | 12 | 0.004 | 0.21 | 10 |
| Hilali-Khan | 12 | 0.000 | 0.001 | 12 |
| Arberry | 12 | 0.009 | 0.20 | 11 |

Across the 48 control scans the median is 0.002; 37 are below 0.01, 45 below 0.05, and two reach 0.2. The verses, their subject, the religious register and the fame of the passage are the same in every column. Hilali-Khan is a year older than Sahih International and equally modern in style, and it never left zero. It is also the loosest match of the four: it carries bracketed commentary and runs 12% to 40% longer on the same verses. Eleven of the Sahih International passages were rescanned the same night and every score came back within 0.02, so the contrast is not scan-to-scan noise.

The two control scans near 0.2 matter. One is Pickthall on a passage where Sahih International scored 0.47, and the other is Arberry on the longer passage. They show that a second translation can pick up a little warmth on the same verses, so "only one wording is ever warm" would be too strong. Neither was labeled AI.

The 12 passages came out of 118 distinct Sahih International scans, most of them picked from a heat map of that translation. Those picked windows are warm as a set: the 44 distinct windows under 500 words have a median of 0.033, which is higher than 87% of all scans in this study, and 16 of the 44 are at 0.1 or above. They say little about the translation as a whole, because they were chosen for heat. The better guide is an earlier unselected sample: windows starting at the same evenly spaced verses in all five translations (24 planned, 23 with a scan in every translation). There Sahih International had a median of 0.011 and a maximum of 0.18, against medians of 0.0001 to 0.002 for the others. So the translation is mildly warmer than the others throughout and clearly hot only in places. The control says that where it is hot, the others are not. It was the warmest of the five in 17 of 23 windows (Wilcoxon p = 0.02) and nothing was labeled AI in any translation.

### A passage we did not pick

All 12 passages came out of our own search in one translation, so they could favor it. GPTZero's list gives a way around that. Its example of a Middle Eastern religious translation is Quran 64:1-12, found on 29 November according to the list, and it is not one of ours. The listed scan uses the Sahih International wording with verse numbers and scores 100% AI.

On 23 December we scanned those verses in the five translations, one verse per line and without verse numbers. Before scanning we wrote down a prediction: 0.75 or more for Sahih International and less than 0.25 for each of the others.

| Translation of 64:1-12 | Words | Document score | Mean sentence score |
|---|---|---|---|
| Sahih International (1997) | 362 | 1.000 | 0.86 |
| Yusuf Ali | 401 | 0.018 | 0.14 |
| Pickthall | 378 | 0.001 | 0.02 |
| Hilali-Khan | 473 | 0.001 | 0.03 |
| Arberry | 365 | 0.001 | 0.05 |

The prediction held. We knew the listed score when we wrote it, so the real test was the other four translations. This passage was still found because one translation is hot on it. It removes our own selection, and it cannot show whether another translation is hot somewhere else.

### King James against modern translations

Matthew 5:1-20 scored 0.166 in the King James Version (400 words, verse numbers removed). The same verses scored 0.001 in the World English Bible, 0.000 in the Bible in Basic English and 0.001 in the Open English Bible. A 300-word cut of the same KJV opening scored 0.34.

For one KJV passage that scores above 0.75, the same verses in the 1901 American Standard Version, a light revision of the KJV, scored about 0.2, with a mean sentence score near 0.66. A close variant kept part of the signal. This fits the earlier version of GPTZero's list, which named the KJV family together.

This comparison is weaker than the Quran one: one passage against three modern translations, and one against a revision.

### The Book of Mormon

The Book of Mormon (1830) imitates King James style for a whole book. Of 57 scans, 56 scored 0.05 or less (median 0.001). The exception, at 0.197, is the chunk that reproduces part of the Sermon on the Mount from the KJV nearly word for word. Archaic biblical style alone leaves the detector cold.

A caveat: our own KJV window of the corresponding chapter (Matthew 7, 316 words) scored only 0.06. The two windows start and end at different verses, and scores are known to swing with the boundaries, so the Book of Mormon chunk shows that copied KJV wording can be warm inside another book. It is no clean comparison of how much heat the copy keeps.

### Famous documents

| Text (one window each) | Words | Document score |
|---|---|---|
| US Constitution, opening | 329 | 0.000 |
| Declaration of Independence | 348 | 0.003 |
| Washington's Farewell Address | 322 | 0.001 |
| FDR's first inaugural address | 394 | 0.003 |
| Steve Jobs, Stanford commencement speech | 396 | 0.000 |
| Genesis 1, King James Version | 314 | 0.000 |
| Openings of 14 famous novels | 382 to 586 | 0.023 at most |

Each of these is a single window, which says little about the rest of the document. The Universal Declaration of Human Rights shows why. Our first scan of it, 375 words from the opening of the UN page, scored 0.001, while GPTZero's list shows another passage of the same declaration at 100% AI. On 23 December we scanned three windows of it, word for word from the UN page as archived on 30 December 2019:

| Window of the Universal Declaration | Words | Document score | Mean sentence score |
|---|---|---|---|
| Page introduction and full preamble | 415 | 0.003 | 0.06 |
| Full preamble | 320 | 0.019 | 0.20 |
| Second half of the preamble to the first words of Article 4 | 320 | 1.000 | 0.94 |

The last two windows are the same length and share 189 words in a row. One is labeled human and the other AI. The hot window is the passage from GPTZero's list, cut at the same words but in the UN page's own capitals and line breaks, which differ slightly from the listed scan.

So a cold window does not clear a document, and nothing in the first table shows that the Constitution or the Declaration of Independence has no hot passage. What the tables do show is that fame alone does not make a passage hot. The full preamble is surely no less famous than the window that starts halfway through it. In a separate analysis, an open language model found the Constitution window and Genesis 1 about as predictable as the hottest KJV passages, and both score zero. Genesis 1 is the KJV itself, and most KJV windows we scanned are cold, so heat is specific to certain passages there too. We did not run older GPTZero versions, so any comparison with 2023 rests on the press reports.

### Sentence scores and the document score

![Document score against sentence scores](figures/A2_sentence_vs_document.png)

All 4,060 scans have a highest and mean sentence score, and the numbers below use all of them. The figure leaves out the 250 scans that overlap a withheld passage. Three things stand out.

The document score is a steep function of the mean sentence score and sits far below it. The two rank almost identically (Spearman 0.94), but the mean sentence score exceeds the document score in 99.3% of scans. The median ratio is about 10 over the 1,711 scans with a document score above 0.0001 and about 17 over all scans with a nonzero score; below 0.0001 the ratio is dominated by rounding. A scan with a mean sentence score between 0.3 and 0.5 has a median document score of 0.07 (198 scans). Between 0.5 and 0.9 the median is 0.27 (249 scans). Above 0.9 all 16 scans score 0.5 or more and their median is 1.00. That jump produces the two-valued top end.

A document is called AI only when nearly every sentence is hot. All 43 scans with a document score of 0.5 or more have a mean sentence score of at least 0.77 and a hottest sentence of at least 0.84. The reverse does not hold: of 265 scans with a mean sentence score of 0.5 or more, 222 (84%) have a document score below 0.5, and 70 scans with a mean of 0.8 or more range from 0.28 to 1.00.

Sentence-level heat therefore disagrees with the document verdict often. Of 395 scans with at least one sentence at 0.5 or above, 101 (26%) have a document score below 0.1 and 17 are below 0.03. Someone reading the sentence highlights would see far more "AI" than the document score reports.

Sentence scores within one scan are close to constant. In the 1,686 scans with every sentence score, the median within-scan standard deviation is 0.0006, and in 92.7% of them all sentences fall on the same side of 0.5. For a 300 to 400 word text the sentence scores behave like one number for the passage. Most of the 123 scans with sentences on both sides are long (73 are 750 words or more).

## Methods note: packed scans, splices and layout

Early on, to save words, we packed several short documents into one request (38 requests holding 112 documents, 76,000 words). The request-level document score stayed low (0.0014 at most), but three documents picked up hot sentences: a section of Alice in Wonderland (highest sentence 0.82), a Sherlock Holmes section (0.50) and a GPS product page (0.55). Scanned alone, the same three texts had highest sentence scores of 0.11, 0.04 and 0.003.

A direct test confirmed the cause. In a 2,820-word request made of the Alice section followed by the opening of a different novel, 24 consecutive sentences just before the switch scored 0.5 or more (0.82 at most), every other sentence stayed near 0.01, and the document score was 0.0002. When only 319 or 381 words preceded the switch, no sentence passed 0.1. The same thing turned up unplanned in the Gutenberg sweep: a 357-word window that held the end of one magazine story and the start of the next scored 0.74 to 0.94 on the first story's eight sentences and 0.00 to 0.09 on the second's, with a document score of 0.0000. The story ending alone scored 0.003 on its hottest sentence.

The counts are too small for a rate comparison (3 of 112 packed documents had a sentence at 0.3 or above, against 5 of 772 comparable single-document scans, one of which is the story splice). The within-text comparisons carry the evidence. Sentence heat near a change of source says nothing about either text, so we scan one document per request and treat heat-map readings as leads to confirm with a standalone scan. In all of these cases the document score stayed near zero, so splices alone produced no false document-level verdict.

Layout matters too. Our logs contain 40 sets of scans with the same words and a different layout (36 pairs and 4 triples). In 37 of them only whitespace differs, verse per line against one block for example. Across those 37 the median spread is 0.011, four exceed 0.05 and two exceed 0.2, the largest being 0.18 against 0.45. The other three sets also differ in punctuation or edition, and one of those moved by more than 0.2. Direction is not consistent: the version with more line breaks scored higher in 21 sets and lower in 12, and 7 had the same number of breaks. For scale, 28 texts were scanned twice as identical strings: 20 returned the identical score and the largest difference was 0.018. We also saw a page's own section headings, and PDF-extraction junk, each push a warm passage to the top of the scale; those cases involve withheld passages, so we give no numbers. A hit should be diffed against its source and rescanned in the source's own layout. A planned follow-up study will measure these effects. Until then, the dropped headings and short paragraphs described under Data and method mean that some cold scores in this paper might have been higher on the complete text. In the one case we checked, the opening of the Universal Declaration page, the score went from 0.001 to 0.003.

## Interpretation

The translation controls rule out content, genre, religious register and fame as sufficient causes, because all of them are shared by texts that score zero. What is left is the specific sequence of words. The King James Version and Sahih International are plausibly the English renderings quoted verbatim most often online, and the other warm texts (a widely used license, a professional code copied into hundreds of filings, a charter preamble) are also texts that exist in many identical copies. So is the Universal Declaration. One reading is that the detector treats heavily reproduced sequences like generated text.

We cannot test that directly. We have no access to GPTZero's training data, and in a separate analysis an open model's predictability score did not pick out the hot passages: many texts that are just as memorized are cold. The Universal Declaration makes the same point, since its preamble is presumably copied about as often as the articles after it and stays cold. "Heavily reproduced" is also our description of the hot texts after the fact; we did not measure copy counts. The claim we can support is the narrow one: the scripture false positives we could test belong to one exact wording, and the same content in other words is cold.

Panthi found that figures carried the heat in earnings releases and wording did not. In scripture there are no figures, and changing the words removes the heat. Both fit a detector that reacts to exact reproduction of a familiar sequence, whatever it is made of, but that is a guess spanning two studies.

## Limitations

- The hot groups were searched on purpose, and their scans overlap heavily. Counts for those groups describe our search.
- The Quran control covers 12 passages of one translation, chosen as its hottest windows, and three of them overlap, so it rests on 10 or 11 independent passages plus the one external passage. The Bible comparison rests on two passages. We ran no word-substitution test.
- The heat search was one-sided. We mapped one Quran translation in full and the King James Bible in part, and scanned the other translations only on verses chosen from those maps or at evenly spaced points. A passage that is hot only in another translation would not have been found.
- One model version, about four weeks, English only, mostly 300 to 450 words.
- Most famous documents were scanned in a single window, which says little about the rest of the document. We did not rerun older versions.
- Many web and book texts lost headings or short paragraphs when they were collected. The scripture comparisons are not affected.
- Model version is recorded only for the 1,686 cached responses, which include 70 of the 124 scans at 0.3 or above. The others are attributed to the same model by run date.
- We did not scan AI-written text, so we cannot say what the cold scores cost in recall.
- Eight passages are withheld. Their text and scans will be released when the bounty review closes.

## Disclosure

The author has a financial interest in this topic. GPTZero runs a public bounty program that pays for false positives. Seven passages from this study were submitted to it: some have been accepted for payment and others are still being reviewed. The eight withheld passages stay unnamed while those claims are open, so for now readers cannot check them.

This paper will also be entered for the monthly prize GPTZero offers for research that uses its detector. The scans were made on an API plan that GPTZero sponsors (2 million words a month). GPTZero had no part in the design, the analysis or the text.

## Use of AI tools

AI assistants did much of the work. Anthropic's Claude wrote the collection, scanning and analysis scripts, ran scans, checked hits against dated sources, reviewed the analysis and drafted this text. Google's Gemini collected source texts and ran scans in some rounds. The author directed the work and is responsible for any errors.

## Data and reproducibility

The central comparison can be checked by anyone with a GPTZero account. `matched_translations.csv` lists 45 scans: the eight passages from our own search that are not withheld and the external passage, each in five translations, with verse numbers, word count, scores and a checksum of the exact text. `rebuild_texts.py` downloads the translations from tanzil.net and rebuilds the texts. `declaration_windows.csv` gives the scores, the first and last words and a checksum for the three windows of the Universal Declaration. The translations are under copyright, so we list the verses and do not republish the text.

The 32 control scans in that file have a median of 0.001 and a maximum of 0.21. The four passages left out have the four highest Sahih International scores of the 12 (above 0.9), so the public subset understates the contrast in the full table.

The other numbers can be checked only by us for now. The full data folder and the analysis scripts name the withheld passages, and both will be released when the bounty review closes.
