# Toolsmith hand-over

## Files written (bytes)
| File | Bytes |
|---|---|
| WORK/RULES.md | 17453 |
| TOOLS/lint_metadata.py | 10094 |
| TOOLS/allow-terms-base.txt | 1350 |
| TOOLS/extract_chats.py (re-runnable chat extractor) | 1631 |
| TOOLS/selftest/dirty.md, clean.md | small |
| WORK/fedkb/extra-terms.txt, WORK/rheem/extra-terms.txt | selftest seed only (see limits) |
| WORK/_sources/chats/*.md | below |

## RULES.md check
192 lines. Written in 3 parts (one fs_write, two fs_append). Sections 0 to 12 appear once each, in order (checked with grep on "## "). I did not diff it against the message by machine, because the message is not on disk. Copied block by block.

## Self-test (dirty.md counts by rule)
| Rule | fedkb | rheem |
|---|---|---|
| CR | 4 | 2 (no standalone CR/CRs, as specified) |
| ACCOUNT | 1 | 1 |
| URL | 3 | 3 |
| TAG | 4 | 4 |
| OWNER | 2 | 2 |
| PERSON | 3 | 3 |
| TERM | 4 | 0 (Amazon only) |
| EXTRA | 2 | 2 |
| IDLIKE | 3 | 3 |
| PATH | 2 | 2 |
| IDENT | 5 | 5 |
| Total | 33 | 25 |

clean.md: "0 violations" for fedkb and rheem. The public docs.aws.amazon.com link passes.

## Real files (many findings expected)
| File | Line | Total | By rule |
|---|---|---|---|
| experience-metadata/amazon/dynamic-brd/01-flows.md | dbrd | 1035 | IDENT 763, PATH 102, TERM 76, CR 38, PERSON 19, IDLIKE 19, TAG 13, OWNER 5 |
| experience-metadata/rheem/00-overview.md | rheem | 47 | TAG 42, IDENT 4, OWNER 1 |

## Chat extracts (WORK/_sources/chats)
| File | Source | Rows kept | Bytes |
|---|---|---|---|
| fedkb.md | chat-16 (ts before 2026-12-02 only) | 26 | 44828 |
| ragas.md | chat-21 | 23 | 24781 |
| dbrd.md | chat-27 | 21 | 31952 |
| rheem.md | chat-28 | 38 | 25916 |
| mewt.md | chat-29 | 24 | 16683 |
| infor.md | chat-32 | 40 | 27943 |
| portfolio.md | chat-43 | 89 | 29037 |

All 7 read. No bad JSON rows. Only user and assistant rows with non-empty string content are kept.

## Known limits of the lint
- WORK/fedkb/extra-terms.txt and WORK/rheem/extra-terms.txt hold a 2-line selftest seed (zorbglat, one regex). Writers must overwrite them. Other lines have no extra-terms file yet (the lint skips missing files).
- Selftest only proves the sample lines. Real text may hit edge cases.
- IDENT flags every unlisted camelCase, PascalCase, snake_case or UPPER_SNAKE token, including public ones (for example "React Hook Form" is fine, "StepFunctions" is not prose). Writers add public names to allow-terms.txt. Words in code blocks are linted like other text.
- IDENT skips tokens inside file paths (PATH reports those) and text inside any URL. Internal URLs are reported as URL.
- PascalCase needs two or more capitalized parts, so "DynamoDB" must be in the allow list (it is). Single words like "Kafka" never count.
- TERM uses whole words, case-sensitive. Short terms (DC, DA, LA, FH, EP, SIM) hit capitals in prose, and give false positives such as "LA" for Los Angeles or "SIM card". "Coral", "Brazil", "Bishop" also hit the plain words.
- PERSON name words (Jane, Daniel, Sai, Kyle, Sekar) hit any use of those words.
- IDLIKE hex rule needs a digit and a letter a-f, so it can hit long plain numbers mixed with letters like "decade1" is 7 chars hex-like only if all chars are 0-9a-f.
- The standalone CR rule (Amazon lines) hits the word "CR" anywhere, even in other meanings.
- Public hosts allowed: docs.aws.amazon.com and aws.amazon.com only. Any other amazon.com host (for example w.amazon.com) is flagged.
- Markdown files only for folders. The lint does not read tables differently from text.
