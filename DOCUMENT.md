# Assignment 3 — Progress and Design Notes

## Milestone 3 — Person A: Query Evaluation and Parser Ownership

### November 26: Select measured control-query candidates

After merging the teammate changes (engine 7bdb128), used Person C's existing
`scripts.evaluate.evaluate` function to run 12 candidate controls, three times
each, against the uploaded index with recovered document lengths. No application
function or teammate-owned script was edited. The detailed result file stays
local under ignored eval/; no additional deliverable is introduced.

QUERY_NOTES.txt now proposes a primary 20-query set: the ten problem-query
comments already drafted for C and ten explicitly listed controls. Existing
useful topic queries were retained; machine learning symposium, multimedia
information retrieval, computational geometry, and machine learning repository
were added as measured control candidates. Their returned URLs provide concrete
support for the intended topics. A control is judged useful for its stated intent,
not perfect: MARS URL variants, for example, remain a diversity limitation.

Two tested candidates were not accepted as clean controls. The seismic-bumps
dataset query puts the intended dataset first but a word list second, and uses
partial fill-in after two AND matches. The software-engineering-admissions query
puts a site map above direct admissions information. These observations prevent
selecting controls solely because the first query word appears in the result.

Slowest median in this batch was 144.6 ms. This is not evidence that the merge
made search faster: cache state and load differ between runs. No ranking weights
were tuned. These judgments use result URLs and declared intents; archived HTML
was not inspected, and the team should confirm the working classification.

The original candidate file is unchanged. C should adopt the agreed primary set
in scripts/queries.txt and TEST.txt before the next comparison, preserving earlier
output and using the same final queries for before/after runs. ACM remains a
supplemental ambiguity check, not a fabricated poor example. All four M2 queries
were already evaluated; they are not an independent M3 requirement to keep a
poorly justified good/bad label. The first Person A checklist item now has a
complete proposed 10/10 classification with reasons, pending team relevance
review. Delivery to C and measured after-change improvements are still pending.

Validation: reviewed all 12 query blocks and their top-five URLs, recorded the
selection and rejected cases, and checked git diff --check. This step modifies
only QUERY_NOTES.txt and DOCUMENT.md; no test rerun is needed for unchanged code.

### November 26 scope clarification and Person C handoff draft

The required M3 deliverables remain code, plain-text README.txt and TEST.txt,
and the in-person demo. The evaluation output is an internal working reference,
not an additional submission report. Added `/eval/` to .gitignore after confirming
no files in that folder were tracked. Both existing evaluation files stay local;
they are not included in the suggested commit. index/ remains ignored too.
If Person C packages by filesystem rather than Git, exclude eval/ from the zip.

Updated QUERY_NOTES.txt with a concise ten-query problem list for C's TEST.txt
comments. Each issue refers to observed ordering in engine e16b740's reference
run and an explicit search intent, such as a faculty profile, course page, or
admissions instructions. Examples include Git metadata above Eppstein's profile,
lab schedules for ICS 33, and a handbook/site map above admissions pages.
The list avoids treating the ambiguous ACM query as automatically wrong.

These comments are a handoff draft. They do not establish that all ten pages
were inspected, that fixes have succeeded, or that ten good controls have been
confirmed. Existing rankings support an ordering concern, not a claim that every
returned page is unrelated. Similar URL variants alone do not prove duplicate
content. The final good/poor query grouping still requires review, and any later
improvement claim needs the same queries run after the change.

The handoff instructions distinguish implemented mechanisms (length damping,
sparse offsets, partial fill-in) from measured improvements. Since those mechanisms
already existed during this run, the notes cannot attribute before/after gains
to them without older evidence. The optional title field remains deferred.
Person C owns final TEST.txt formatting; no separate report or replacement
evaluator was introduced. The notes are ready to share, but no message was sent
and receipt by C has not been confirmed.

Person A checklist at this point:

- 20 candidates have been run; ten ordering concerns are drafted. A verified
  good/poor evaluation split and before/after conclusions are not complete.
- Title work is explicitly deferred in writing: complete.
- Notes for TEST.txt are prepared; delivery to C remains to be confirmed.

Validation: checked the draft against saved query output, confirmed eval/ was
untracked before ignoring it, and ran git diff --check. No application function,
test, index file, or teammate-owned module changed in this step.

### Latest step: Run the 20 queries on the uploaded index

Completed November 25, 2026 using engine commit `e16b740`. Earlier readiness
and demo sections below are historical: the index is now available, and the
current Searcher has real-length loading and partial-match fill-in.

Files:

- `eval/current-m3-2026-11-25.txt`: unedited output from Person C's existing
  evaluation helper, including all 20 top-five lists, scores, AND counts, first
  timings, and median timings from three runs per query.
- `eval/current-m3-2026-11-25-provenance.json`: original index file sizes and
  SHA-256 hashes, engine revision, recovered-length method, and scope limitations.
- `QUERY_NOTES.txt`: measured-run summary and preliminary per-query relevance
  observations to support Person C's eventual TEST.txt.

The upload supplied index.txt, offsets.tsv, and doc_ids.tsv but omitted
doc_lengths.tsv, which the current Searcher requires. Without altering those
three files, a one-off streaming scan summed the stored tf values by doc_id and
wrote index/doc_lengths.tsv. This exactly recovers lengths for the indexed
token occurrences: imp is already part of tf and is not added again. The scan
checked consecutive document IDs, posting ID ranges, positive tf, and
`0 <= imp <= tf`. It found 53,792 documents, 60,147,577 token occurrences, and
305 zero-length documents. The generated file remains ignored under index/.
No production function, ranking constant, or index format was changed.

This is not the team's planned full rebuild: it does not skip giant pages or
establish build-memory compliance. The original index build revision is unknown.
File hashes identify this upload for future comparisons. Current M3 scoring,
sparse offsets, real recovered lengths, and fill-in were already active, so the
run must not be called an original M2 baseline or evidence of improvement over M2.
It can serve as a reference before future changes if the team agrees.

Command used (inside the isolated dependency environment described earlier):

```bash
python -B -m scripts.evaluate --index index/ --queries scripts/queries.txt --top 5 --repeat 3 --label current-m3-uploaded-index-recovered-lengths --out eval/current-m3-2026-11-25.txt
```

Observed results:

- The uploaded index contains 1,066,417 terms; index + offsets occupy 143.2 MiB.
- All 20 queries returned at least five AND matches; these top-five lists did
  not require partial fill-in. The displayed match count is AND-only.
- Slowest median was 286.0 ms for master of software engineering. Mean median
  was 64.6 ms; no first or median timing exceeded 300 ms in this run. This is
  machine-specific evidence, not a guarantee or a memory measurement.
- The report header's 21:48 is host UTC, equivalent to 13:48 PST. No code was
  changed solely to rewrite the helper's timestamp formatting.
- MSWE's first result is the program homepage. The old DVD.txt complaint does
  not describe this run. Eppstein's top three are Git log files; ICS 33 returns
  lab schedules; several person queries put indirect pages above profiles.

Per-query quality labels are preliminary, based on URLs and intended topics,
not inspected archived HTML. The initial candidate grouping is not a verified
10-good/10-poor split. Next: review contents or discuss intended relevance with
the team, confirm poor-query reasons, select further controls if needed, and
share the evidence with C. No before/after improvement claim is complete yet.

Updated November 25, 2026. Person A owns query evaluation notes, parser tests,
the optional title signal, and any needed query/console adjustments. Ranking
math and index access remain with Persons B and C.

### Step 1: Prepare the evaluation record

Location: `QUERY_NOTES.txt` (plain text). No application function was changed
in this step because recording a baseline comes before further ranking changes.

The file lists 20 candidate queries: 10 possible controls and 10 possible difficult
queries. It includes all four required M2 queries. Each query has an expected
page type and a concrete relevance check. Actual URLs are intentionally not
invented. The notes about maven-contents.txt, publication lists, and DVD.txt are
reports from the team plan, not results independently reproduced here.

The recording template asks for the engine revision, index build, top 5 URLs,
elapsed time, match-count definition, expected URL, initial quality and reason,
and corresponding after-change observations. Save the same queries for both
runs. Candidate groups must be corrected after measurement: the final set must
contain at least 10 queries actually observed to perform poorly initially in
relevance, runtime, or both, with good queries serving as controls.

Current limitations:

- The working project is the repository root; no nested `assignment3/` directory
  exists here. The root `CLAUDE3.md` was used as the plan.
- Neither `index/` nor `data/` exists locally, so no real baseline was run.
- `ranking.py` already includes length damping and the new parameters.
  `Searcher.search` currently supplies placeholder lengths of 1. Results from
  this code must not be presented as the unchanged M2 baseline. The professor
  does not require reverting to M2: the team can freeze and measure this version
  before further changes, noting what was already implemented. Saved M2 results
  or a compatible M2 revision are needed only for claims comparing against M2.

### Optional title signal: deferred for now

Keep the existing `(tf, imp)` parser output and `doc_id:tf:imp` posting format.
Title occurrences already contribute to `imp`, alongside bold and heading text.
No separate title count or independent title weight was added. This avoids a
format change before a team agreement and keeps Person B's posting work separate.
Revisit only if the team explicitly freezes a new title field and rebuild plan.

### Next steps and handoff

1. Obtain a compatible index and freeze the baseline revision, or obtain the
   team's saved baseline records with their revision and index details.
2. Run/review the candidates, fill actual URLs and reasons, and replace candidates
   as needed to reach at least 10 verified poor queries and a useful control set.
3. Give the completed notes to Person C for the evaluation helper and `TEST.txt`.
4. Re-run the same queries after the team's changes and explain improvements and
   any control-query regressions. Console match-count wording may need updating
   once Person C finalizes AND fill-in semantics.
5. Prepare a demo explanation of tokenization, stemming, stop words, important
   tag extraction, and the full query path.

Validation for this step: checked all 20 candidate entries and the four required
queries. No search quality, performance, or full-corpus claims have been verified.

### Professor instructions checked before the first M3 commit

The supplied full specification and current course notice take priority over
the team's planning file. The current notice says interviews are in person;
ignore the older online screen-sharing and camera instructions.

- Evaluate at least 20 queries for both ranking quality and runtime. At least
  half should start poorly in either criterion; the other half should perform
  well. The candidate list is not proof that this requirement has been met.
- Record improvements using general methods and preserve good-query behavior.
  Do not hard-code special ranking rules for the evaluation queries or URLs.
- Submit all project programs, README.txt, and TEST.txt in the zip. Both named
  documents must be plain text. README.txt must explain index building, starting
  the interface, and running a query, with enough setup detail to reproduce it.
- TEST.txt needs tested queries, comments identifying initial problems, and
  explanations of changes actually made. Top-5 tables and screenshots are not
  required for M3; QUERY_NOTES.txt holds optional internal evaluation evidence
  and does not replace TEST.txt. No separate M3 PDF is specified in this notice.
- A console interface is allowed. Keep the developer response-time target of
  at most 300 ms, disk-based postings, and a memory footprint smaller than the
  index size for both indexing and search.
- The professor requires important-text weighting, which the existing imp field
  already supports for titles, headings, and bold text. A separate title field,
  the exact BM25-style formula, and partial-match fill-in are team design choices,
  not explicit professor requirements. Deferring the separate field is acceptable.
- Every member must attend the in-person interview and explain the entire engine,
  including design choices and tradeoffs. Missing the interview means zero for
  the entire assignment under the current notice.
- Check the current Canvas due date. The supplied notice allows at most two late
  days with a 25% grade penalty; older example dates are not the current schedule.

This review changes evaluation and handoff notes only. No parser or ranking
function needs changing based on these instructions at this step. Actual query
evaluation remains pending a compatible index.

### Step 3: Test the console with a real temporary index

Function: `ConsoleIntegrationTests.test_search_command_uses_real_temporary_index`.
Location: `tests/test_console_integration.py`.

This test can run before the teammate's full corpus index is ready. It creates
three synthetic documents in a TemporaryDirectory: an ACM chapter page, a
software engineering master's program page, and an unrelated page. It uses the
real parser, tokenizer, Indexer, partial-index merge, Searcher, retrieval, ranking,
and main command. Only interactive input is mocked, and printed output is captured.

Processing steps:

1. Convert each synthetic HTML page into tokens and add its Document to an
   Indexer configured to flush after each document.
2. Flush and merge the partials into a real on-disk index in the temporary folder.
3. Call `main(["search", "--index", temporary_path, "--top", "1"])`.
4. Supply blank input, `ACM acm`, `master of software engineering`, `!!!`, and
   `quit`. This checks blank-input handling, normalization and deduplication,
   the multi-term query path including `of`, no-term input, and normal exit.
5. Verify that the matching synthetic URLs, rank and score labels, match counts,
   timing labels, no-results message, and goodbye message appear. The unrelated
   URL must not appear. No specific timing value or ranking score is asserted.
6. Exit TemporaryDirectory and verify the temporary index directory is gone.

No production function, posting format, scoring parameter, teammate module, or
formal index is changed. Synthetic documents and generated index files are not
committed. This is an integration regression test, not evidence of full-corpus
relevance, a 20-query baseline, memory compliance, or the 300 ms target.
The current Searcher still passes placeholder document lengths to ranking; this
test does not claim that Person C's final length wiring or fill-in is complete.

Validation: all 86 tests passed, including the new integration test. Dependencies
from requirements.txt were installed under `/tmp/assignment3-m3-deps` and tests
ran in `/tmp/assignment3-m3-venv`, avoiding changes to the system Python or the
repository's dependency declarations. In a normally configured project environment,
run `python3 -B -m unittest discover -s tests -p test_console_integration.py -v`
for this test, or omit the `-p` option for the complete suite.

Full-corpus query evaluation remains pending an actual index or saved results.
The independent temporary-index check is now complete and can be handed to C
as a regression check when the remaining backend changes arrive.

### Step 4: Person A in-person demo walkthrough

This is a preparation guide, not a claim that the mock interview or full-corpus
evaluation has been completed. No application function changes in this step.
Examples below were executed with the actual parser and tokenizer in the
isolated temporary environment from Step 3.

#### Show the indexing-side text processing

Start in `src/corpus.py`: `iter_documents` yields a Document with a sequential
ID, fragment-free URL, and Unicode HTML string. Then show `src/parser.py`.
`extract_text` removes scripts/styles, ignores comments, and visits each text
node once. Checking its ancestors identifies important text without counting
nested important tags twice. This does not evaluate CSS visibility.

Use this small page to explain the behavior:

```html
<title>Machine Learning</title>
<h1>Learning <strong>machines</strong></h1>
<p>Master of software engineering, ab12 and 3rd.</p>
<script>hidden</script>
```

`extract_text` returns:

```python
(
    "Machine Learning Learning machines Master of software engineering, ab12 and 3rd.",
    "Machine Learning Learning machines",
)
```

`extract_tokens` calls the same tokenizer on both strings and counts occurrences:

```python
{
    "machin": (2, 2), "learn": (2, 2), "master": (1, 0),
    "of": (1, 0), "softwar": (1, 0), "engin": (1, 0),
    "ab12": (1, 0), "and": (1, 0), "3rd": (1, 0),
}
```

Each tuple means `(total frequency, important frequency)`. Title and heading
occurrences already count in total frequency. The nested strong tag does not
produce an extra occurrence of `machines`. Script content never becomes a token.
The parser records evidence; ranking decides how much additional weight to give it.

#### Explain the tokenizer and query preparation

Open `src/tokenizer.py`, then `src/query.py`.

- `tokenize` lowercases, matches `[a-z0-9]+`, and Porter-stems every occurrence.
  The stem cache avoids recomputing stems for repeated word forms. This regex
  uses ASCII letters/digits; it is not full Unicode word segmentation.
- Stemming improves matches between word forms but is not semantic understanding:
  it can produce stems that are not dictionary words.
- Indexing keeps repetitions because frequency affects ranking. Query preparation
  removes duplicate stems because repeating a term does not change AND matches.
- Stop words remain because the assignment disallows stopping. In particular,
  `of` in the master's program query is searched, even though its posting list
  can be long.

Verified examples:

```python
tokenize("Running runs ab12 3rd")
# ["run", "run", "ab12", "3rd"]
parse_query("Running runs ab12 3rd")
# ["run", "ab12", "3rd"]
parse_query("master of software engineering")
# ["master", "of", "softwar", "engin"]
```

#### Walk the complete search path

1. `src/main.py: main` reads the search arguments and calls `run_search`.
2. `src/search_cli.py: run_search` opens one Searcher and prompts repeatedly.
3. `src/searcher.py: Searcher.search` calls `parse_query`, checks terms, orders
   them by posting-line size, and requests postings from IndexReader.
4. `src/index_io.py: IndexReader.lookup` seeks to a term's line on disk. It does
   not load the entire inverted index. The current reader still stores the full
   offset table; sparse offsets are Person C's planned memory improvement.
5. `src/retrieval.py: intersect` merges doc-ID-sorted lists using forward pointers
   and retains pages present in every list. Term ordering must stay aligned with
   document frequencies and per-term postings passed to ranking.
6. `src/ranking.py: rank` sums damped term-frequency weights times `log10(N/df)`,
   using important-text evidence, and selects top k. Higher scores come first;
   smaller document IDs break ties. Explain that this is BM25-style TF damping
   with the project's IDF, not a claim of a complete standard BM25 implementation.
7. Searcher maps IDs to URLs. The console displays rankings, scores, match count,
   and elapsed milliseconds. Timing surrounds only `Searcher.search`, excluding
   initialization, input waiting, and output formatting.

#### Distinguish current behavior from planned M3 behavior

- Current Searcher supplies lengths of 1 and an average of 1, so document-length
  correction is not yet using real page sizes even though TF saturation exists.
- Current matching is AND-only; missing terms yield no results. Partial-match
  fill-in has not landed. Currently `Matches` means all AND matches before the
  top-k cutoff; revisit this explanation after Person C's interface changes.
- Important tags share the imp field. An independent title weight is deferred.
- Unit/integration tests do not prove the full-corpus memory or latency targets.
  Do not claim sparse offsets, real length normalization, completed 20-query
  evaluation, or measured improvements before they are implemented and measured.

Practice answering why shared tokenization matters, why stop words stay, why
important counts are a subset of total counts, how sorted postings support AND,
why long pages can dominate raw frequency, and why postings remain on disk.
All team members must understand the whole pipeline, including teammates' parts.

Validation: executed the displayed text extraction, token counts, and query
examples against real code; checked `git diff --check`. This documentation-only
step does not require rerunning the unchanged application test suite.

## Milestone 2 — Person A: Query Processing and Console Interface

Updated November 13, 2026. This section describes the current M2 work. The M1
sections below remain as historical notes; the teammate's tokenizer and CLI
have now been merged into the local branch.

### Completed function: `parse_query(text)`

Location: `src/query.py`.

```python
def parse_query(text: str) -> list[str]:
```

This function prepares a user's query for AND retrieval. It returns normalized,
stemmed terms with duplicates removed, keeping their first-occurrence order.

How it works:

1. Call `src.tokenizer.tokenize(text)`, the same function used when indexing.
   This lowercases text, extracts alphanumeric runs, and applies cached Porter
   stemming. No separate query tokenizer or stemmer is introduced.
2. Use `dict.fromkeys` to keep one copy of each normalized term in insertion order.
3. Convert those dictionary keys to a list for the search component.

Deduplication happens after stemming: `running` and `runs` both become `run`,
so the query searches that term once. Repeated terms do not change AND matches.
Stop words such as `of` are kept, including in the fourth required query.
The input is expected to be a string; empty, whitespace-only, and punctuation-only
strings return `[]`. This function does not read the index, intersect postings,
rank results, or handle console commands such as `quit`.

Examples checked with the real tokenizer:

| Input | Returned terms |
| --- | --- |
| `cristina lopes` | `["cristina", "lope"]` |
| `machine learning` | `["machin", "learn"]` |
| `ACM` | `["acm"]` |
| `master of software engineering` | `["master", "of", "softwar", "engin"]` |
| `Running dog runs DOG` | `["run", "dog"]` |
| `ab12 3rd AB12` | `["ab12", "3rd"]` |
| `!!!` | `[]` |

Person C can import it with `from src.query import parse_query` when implementing
`Searcher`. This function uses only the tokenizer and does not require a built index.

### Query test

Location: `tests/test_query.py`, class `ParseQueryTests`, function
`test_query_normalization_and_deduplication`.

The test uses 11 subtests covering all four required queries, empty input,
whitespace, punctuation, case-insensitive repeats, words sharing a stem,
alphanumeric tokens, and stop words. Each case checks a fixed expected result
and agreement with the real indexing tokenizer after ordered deduplication.
No tokenizer substitute is used for this test.

Validation: all 32 tests passed after this change. The default Python environment
was missing `nltk`; adding it also exposed an existing system NumPy/SciPy binary
conflict. Tests were therefore run in an isolated temporary virtual environment
with the declared project dependencies. No project dependency rules were changed.
For normal development, install `requirements.txt` in a clean virtual environment
and run `python -B -m unittest discover -s tests -v` from the repository root.

### Completed function: `run_search(index_dir, k=5)`

Location: `src/search_cli.py`.

```python
def run_search(index_dir: str, k: int = 5) -> None:
```

Runs the interactive console interface. `index_dir` identifies the built index;
`k` is the maximum number of results requested per query and must be positive.
The function returns `None` when the user leaves.

Processing steps:

1. Reject a nonpositive result limit with `ValueError`.
2. Import Person C's `Searcher` and open it once with a context manager, so the
   same index reader and URL mapping can be reused across queries.
3. Prompt with `Search>`, strip surrounding whitespace, and ignore blank input.
4. Exit for case-insensitive `quit` or `exit`, EOF (Ctrl-D on Unix), or Ctrl-C
   while waiting for input. The context manager closes the Searcher on exit.
5. Pass the query string to `searcher.search(query, k=k)`. The Searcher handles
   query parsing, disk lookups, AND matching, and ranking; the console does not
   repeat those steps. Punctuation-only input is passed through for the Searcher
   to handle as a query with no terms.
6. Measure only the search call with `perf_counter` and convert seconds to
   milliseconds. Startup, input waiting, and result printing are excluded.
7. Print the total AND match count, elapsed time, and each result's rank, URL,
   and score. Empty results produce `No results found.` The match count may be
   greater than the number of displayed results. Result order comes from Searcher.

The expected backend interface is `Searcher(index_dir)` as a context manager,
with `search(query, k)` returning `(results, total_matches)`. Each result must
provide `.url` and `.score`. Unexpected backend exceptions propagate rather than
being reported as successful searches; the context manager still handles cleanup.

The import is inside the function so importing the console module does not
require the unfinished Searcher. The real `src/searcher.py` is not present yet,
so calling this function without it will fail at import time. The `search`
subcommand is now wired up by the `main` function described below.

### Console tests

Location: `tests/test_search_cli.py`, class `SearchCliTests`.

| Function | What it checks |
| --- | --- |
| `test_search_output_empty_input_and_exit` | Ignores blank input, trims queries, forwards the requested limit, displays ranked URLs and scores, handles zero matches, and measures search time using a controlled clock. |
| `test_quit_eof_and_interrupt_close_searcher` | `quit`, EOF, and Ctrl-C during input exit without searching and close the Searcher context. |
| `test_nonpositive_result_limit_is_rejected` | Limits of 0 and -1 raise `ValueError` before opening an index. |

These tests use a temporary Searcher substitute and captured console output.
They verify console behavior, not real retrieval or ranking. All 35 tests passed
in the isolated temporary environment used for the previous query-processing step.

### Updated function: `main(argv=None)` — search subcommand

Location: `src/main.py`. This step extends the existing `main` function rather
than adding a second entry point. The module description and help now cover
search as well as index construction and statistics.

Start the console with:

```bash
python3 -m src.main search --index index/ --top 5
```

Arguments and behavior:

- `search` selects the interactive console.
- `--index` is required and supplies the index directory to `run_search`.
- `--top` is an integer, defaults to 5, and must be at least 1. Missing required
  arguments, non-integer limits, and nonpositive limits exit with argparse's
  error message and status 2 before the console starts.
- `search --help` lists the search options and exits successfully.
- The search branch imports `run_search` only when selected, then calls
  `run_search(args.index, k=args.top)`. Query handling and resource cleanup remain
  in the console function. The backend's `Searcher` import still happens there.
- The existing `build` and `stats` commands keep their original arguments and
  dispatch to `run_build` and `run_stats` respectively.

The command is registered, but a real interactive search still requires Person
C's `src/searcher.py`, Person B's retrieval/ranking code, and a built index.
Command help works without these search modules. No real URLs or performance
measurements have been produced by this step.

### Command tests

Location: `tests/test_main.py`, class `MainTests`.

| Function | What it checks |
| --- | --- |
| `test_search_command_forwards_index_and_result_limit` | Dispatches the index path and default/custom result limit to the console. |
| `test_invalid_search_arguments_do_not_start_console` | Missing index, zero/negative limits, and non-integer limits fail with status 2 without starting search. |
| `test_search_help_lists_options` | Help shows both search options and exits with status 0. |
| `test_existing_build_and_stats_commands_still_route_correctly` | Existing commands continue to call their original handlers. |

These tests mock command handlers, so no real index is opened. All 39 tests pass
in the isolated temporary environment. The actual command
`python3 -B -m src.main search --help` also runs successfully, and
`git diff --check` reports no whitespace errors.

### Remaining M2 work for Person A

1. Share the `main.py` search-command change with Person C, who owns the entry point.
2. Test and integrate the interface with Person C's `Searcher` and Person B's
   retrieval and ranking functions. Real query results and report screenshots
   remain pending.

## Milestone 2 — Person B: Retrieval and Ranking

Updated November 13, 2026. Person B owns the two steps between reading posting
lists from disk and showing URLs: `intersect` keeps the documents that contain
every query term, and `rank` scores those documents and returns the best `k`.
`Searcher` (Person C) calls both, so neither function touches the index files.

| Task | Status | Location |
| --- | --- | --- |
| Boolean AND over sorted posting lists | Done | `src/retrieval.py` |
| tf-idf ranking with the important-tag boost | Done | `src/ranking.py` |
| Tests for both | 16 tests passing | `tests/test_retrieval.py`, `tests/test_ranking.py` |
| Run the four required queries on the full index | Done (see below) | — |

### Completed function: `intersect(posting_lists)`

Location: `src/retrieval.py`.

```python
def intersect(posting_lists: list[list[Posting]]) -> dict[int, list[Posting]]:
```

Returns `doc_id -> [one Posting per input list]` for documents present in every
list. The postings in each value follow the order of `posting_lists`.

How it works:

1. Return `{}` if there are no lists or any list is empty.
2. Start the running result from the first list, as `(doc_id, [posting])` pairs.
3. Merge the running result with the next list using two pointers
   (`_intersect_two`). Equal doc_ids are a match and both pointers move. The
   pointer on the smaller doc_id moves alone, because that document cannot
   appear later in the other list.
4. Stop and return `{}` as soon as the running result is empty.

Choices and why:

| Choice | Why |
| --- | --- |
| Two-pointer merge instead of sets or hashing | The index already stores postings sorted by doc_id, so one forward pass over each list is enough, in O(m + n) time with no extra lookup structure. It is the standard textbook method and the basis for skip pointers in M3. The spec only requires AND behavior, so other methods would also be allowed. |
| Merge two lists at a time instead of all at once | Any number of query terms works by repeating the same small step. The running result can only shrink, so later merges compare fewer candidates. |
| Shortest list first (ordered by `Searcher`) | The first running result is as small as possible. For `master of software engineering`, the 2,676 `master` postings are merged first, and only 1,028 candidates are left by the time the 36,042-entry `of` list is reached. |
| Early exit on an empty result | A query with no AND matches skips the remaining lists. |
| Keep the `Posting` objects, not just doc_ids | Ranking needs `tf` and `imp` for each term. Keeping the input order lets `rank` pair `matches[doc_id][i]` with `dfs[i]`. |

`Searcher` builds `dfs` after sorting the terms, so the two orders match. If
that order ever changes, idf values attach to the wrong terms without any error.

### Completed function: `rank(matches, dfs, n_docs, k)`

Location: `src/ranking.py`. Milestone 3 replaced the term-frequency part.
The signature, formula, and reasons are in
[Milestone 3 — Person B: Lengths and damped ranking](#milestone-3--person-b-lengths-and-damped-ranking).
The notes below describe the milestone 2 score that those results were measured with.

```python
IMP_WEIGHT = 1

def rank(matches: dict[int, list[Posting]], dfs: list[int],
         n_docs: int, k: int) -> list[tuple[int, float]]:
```

Returns the top `k` `(doc_id, score)` pairs, highest score first. For each query
term `t` in document `d`:

```
eff_tf   = tf + IMP_WEIGHT * imp
w(t, d)  = (1 + log10(eff_tf)) * log10(N / df_t)
score(d) = sum of w(t, d) over the query terms
```

`N` is the number of documents in `doc_ids.tsv` (53,792), and `df_t` is the
length of the term's posting list.

Choices and why:

| Choice | Why |
| --- | --- |
| `1 + log10(tf)` instead of raw `tf` | More occurrences suggest a page is more about the term, but with diminishing returns: tf 1, 10, and 100 give 1, 2, and 3. A page cannot win only by repeating a word. The `1 +` keeps a single occurrence from scoring 0. |
| `log10(N / df)` as the term weight | Rare terms are stronger evidence than common ones. `of` (df 36,042) gets about 0.17, while `cristina` (df 75) gets about 2.86. This is why the fourth query works without stop-word removal: `of` barely affects the ranking. |
| Multiply the two parts | A frequent but common term still contributes little, and a rare term that appears once still counts. |
| Add `IMP_WEIGHT * imp` to `tf` | Authors put a page's topic in titles, headings, and bold text. `tf` already includes those hits, so a weight of 1 counts each one twice. It is a named constant so it can be tuned in M3. |
| Sum over terms without cosine normalization | Normalization needs each document's vector length, which the M1 index does not store. It is deferred to M3 instead of reading every posting at query time. |
| `heapq.nlargest(k, ...)` instead of a full sort | It keeps only the best `k` while scanning, in O(n log k) time. With 4,199 matches and `k = 5`, a full sort would order thousands of results that are never shown. |
| Ties go to the smaller doc_id | Results are deterministic, so tests and the report do not change between runs. |

### Tests

| File | What it checks |
| --- | --- |
| `tests/test_retrieval.py` (8 tests) | Disjoint lists, a single list, identical lists, partial overlap, three lists with one common document, empty lists, no lists, and posting order following the input lists. |
| `tests/test_ranking.py` (8 tests) | A hand-computed score, the important hit beating the same `tf` without one, a rarer term scoring higher, ties going to the smaller doc_id, top-`k` selection, `k` larger than the match set, no matches, and `IMP_WEIGHT` starting at 1. |

`intersect` was also compared with Python's set intersection on 2,000 random
cases of 1 to 4 lists. Every case returned the same documents, with one posting
per list. All 75 repository tests pass in the project virtual environment
(`.venv/bin/python -m unittest discover tests`). The system `python3` is missing
`bs4` and `nltk`, so five test modules fail to import there.

### Results on the full index

Times are the best of five warm runs on one MacBook, and do not include
`Searcher` startup.

| Query | Terms (df), shortest first | AND matches | Read + parse | `intersect` | `rank` |
| --- | --- | --- | --- | --- | --- |
| `cristina lopes` | `cristina` (75), `lope` (236) | 66 | 0.1 ms | <0.1 ms | <0.1 ms |
| `machine learning` | `machin` (5,957), `learn` (9,340) | 4,199 | 2.5 ms | 1.9 ms | 1.2 ms |
| `ACM` | `acm` (3,345) | 3,345 | 0.5 ms | 0.3 ms | 0.6 ms |
| `master of software engineering` | `master` (2,676), `engin` (7,309), `softwar` (10,573), `of` (36,042) | 1,028 | 12.4 ms | 3.7 ms | 0.4 ms |

Even the worst query takes about 17 ms in total, well under the M3 target of
300 ms. Reading and parsing the long `of` line costs more than intersecting and
ranking combined.

Top results are on topic. Cristina Lopes's faculty profile and her Mondego lab
page are in the top 5. The MSWE program pages are at ranks 4 and 5 for
`master of software engineering`, and the ICS machine learning category pages
are at ranks 2 and 3. The weaknesses below explain the results above them.

### Limitations

1. **Long pages are favored.** These results were ranked without length
   damping, so long list-style pages build up high term counts.
   `machine learning` ranks `maven-contents.txt` first. `ACM` returns five
   publication lists, and `master of software engineering` ranks two homework
   `DVD.txt` files above the MSWE program pages. Milestone 3 addresses this
   by comparing each page's length with the average length. The measured
   top results above are still the milestone 2 ranking.
2. **A one-word query is ranked by term count alone.** Every match shares the
   same idf, so `ACM` is ordered only by how often a page repeats `acm` and how
   often it is in an important tag.
3. **Word order and distance are ignored.** A page with `master` at the top and
   `software engineering` far below scores the same as a page with the exact
   phrase. Fixing this needs word positions or 2-grams, both M3 extra credit.
4. **Near-duplicates fill result slots.** `DVD.txt` and `DVD-random.txt` have
   the same score at ranks 1 and 2. Duplicate detection is M3 extra credit.
5. **All important tags count the same.** A word in `<title>` gets the same
   boost as a word in `<b>`, and `IMP_WEIGHT = 1` has not been tuned.
6. **idf does not change which pages match.** Under AND, every match contains
   every term, so idf only decides which term's frequency matters more.
7. **Each match copies its posting list.** `left[i][1] + [right[j]]` builds a
   new list for every match at every step, and `_score` recomputes
   `log10(N / df)` for each document instead of once per term. Neither is
   noticeable at these sizes, but both are easy to change if timing demands it.
8. **The full posting list is parsed before intersecting.** `intersect` can only
   skip ahead in memory. A binary posting format or skip pointers would avoid
   reading all 36,042 `of` postings when only 1,028 candidates remain.

### Remaining work for Person B

1. Review the top-5 results with Person C for the report, using the
   limitations above to explain unexpected rankings.
2. For M3, add length damping (with document lengths written at build time),
   then retune `IMP_WEIGHT` using the 20-query evaluation set. The damping
   and the length file are in the next section. `IMP_WEIGHT` is still 1.
   `Searcher` does not load `doc_lengths.tsv` yet, so a live query still
   treats every page length as 1.

## Milestone 3 — Person B: Lengths and damped ranking

Updated November 29, 2026. Person B still owns `rank` and the indexer.
`rank` does not open index files. The build writes one length per document,
and Person C's `Searcher` passes those lengths in.

| Task | Status | Location |
| --- | --- | --- |
| Write `doc_lengths.tsv` at build time | Done | `src/indexer.py` |
| Damped tf using each page's length and the average length | Done | `src/ranking.py` |
| Flush a batch by posting count as well as by document count | Done | `src/indexer.py` |
| Tests for lengths, damping, and the posting flush | Done | `tests/test_indexer.py`, `tests/test_ranking.py` |
| Load lengths inside `Searcher` | Done (Person C) | `src/searcher.py` |
| Full rebuild with the 5 MB skip and posting flush | Done (November 28) | `index/` (not in Git) |
| Tune `IMP_WEIGHT` with the 20-query evaluation | Done: 1 → 3 (November 28) | `src/ranking.py` |
| Indexer peak memory below the index size | Not met: 292.8 MB after the fixes, limit 139 MB | see November 28 notes |
| `TEST.txt` | Done (November 29) | `TEST.txt` |
| `README.txt` | Done (November 29) | `README.txt` |
| Submission zip | Done (November 29) | `../submission/assignment3-ms3.zip` |

### Score

```python
IMP_WEIGHT = 3   # was 1; tuned on November 28, see below
K1 = 1.2
B = 0.75

def rank(matches, dfs, n_docs, k, lengths, avg_length) -> list[tuple[int, float]]:
```

`lengths[doc_id]` is that page's token count. `avg_length` is the average
count the page is compared with. For query term `t` in document `d`:

```
eff_tf   = tf + IMP_WEIGHT * imp
norm     = 1 - B + B * (length_d / avg_length)
tf_part  = eff_tf * (K1 + 1) / (eff_tf + K1 * norm)
w(t, d)  = tf_part * log10(N / df_t)
score(d) = sum of w(t, d) over the query terms
```

With `B = 0.75` the norm is `0.25 + 0.75 * (length / avg_length)`. A page of
average length has `norm = 1`. The idf term `log10(N / df_t)` is the same one
used in milestone 2. Top `k` and the smaller-`doc_id` tie break are unchanged.

Choices and why:

| Choice | Why |
| --- | --- |
| Compare each page with `avg_length` | The new information is how long this page is relative to a typical page. A ratio of 1 leaves a typical page unchanged. A longer page gets a larger `norm` and the same `eff_tf` counts for less. A shorter page gets a smaller `norm` and the same `eff_tf` counts for more. |
| Store the length at build time in `doc_lengths.tsv` | Ranking needs one integer per document. Reading every posting at query time to recompute a vector length would load far more of the index than search is allowed to hold. |
| Length is the sum of `tf`, and `imp` is left out | `tf` is the number of stemmed tokens on the page. `imp` is a ranking boost, not extra tokens. Leaving it out of the stored length means `IMP_WEIGHT` can be tuned later without rebuilding `doc_lengths.tsv`. An empty page is stored as 0. |
| Replace `1 + log10(eff_tf)` with the damped `tf_part` | Milestone 2 already had diminishing returns, but a long list page could still win by repeating a term. `tf_part` grows with `eff_tf` and levels off toward `K1 + 1` (2.2). A dump with a huge count cannot pull arbitrarily far ahead of a normal page. |
| `K1 = 1.2` and `B = 0.75` | These are the usual BM25 settings, kept as named constants so they can be tuned after the 20-query check. `B` below 1 is required so a one-token page does not automatically beat a normal page that uses the term more. Dividing the whole score by length does that, which is why the ratio sits inside the denominator with `K1` instead. |
| Keep `log10(N / df)` and `IMP_WEIGHT` | Rare terms and important-tag hits were already doing the right job in milestone 2. Length should scale the term-frequency part only. When two pages have the same length, an important hit still beats the same `tf` with `imp = 0`, and a rarer term still adds more. |
| `rank` takes `lengths` and `avg_length` as arguments | `rank` stays free of file I/O, as in milestone 2. `Searcher` owns how the average is computed and can stay consistent with the file it loads. |

`src/searcher.py` now loads `doc_lengths.tsv` and passes the real lengths and
their mean as `avg_length`, so live queries are ordered with page length.

### Indexer

`Indexer(out_dir, flush_every=15000, flush_postings=500_000)` now keeps a
token count beside each accepted page. On every flush it rewrites
`doc_lengths.tsv` from the full list, in the same order as `doc_ids.tsv`.
A row is `doc_id<TAB>token_count`.

A batch is written when either limit is reached: `flush_every` documents, or
`flush_postings` postings currently in memory. The posting count is the
number of `Posting` objects, one per term on the page, not the sum of `tf`.
A page with no tokens adds a length of 0 and does not spend the posting
budget. A single page that crosses the budget is stored, then flushed.

Choices and why:

| Choice | Why |
| --- | --- |
| Flush on posting count in addition to document count | A batch of 15,000 documents can still hold millions of `Posting` objects when pages are wide. The default budget of 500,000 keeps one partial well under that. `flush_every` stays, so the existing partial-file behavior and the "at least three dumps" rule still apply. |
| Count `Posting` objects, not tokens | The memory cost is one Python object per term on the page. Repeating a term raises `tf` on the same posting; it does not add another object. |
| Rewrite the whole length file on each flush | `doc_ids.tsv` already works this way. The length file has to stay aligned with it, including pages from earlier batches and pages with no tokens. |

### November 28: Rebuild, 20-query evaluation, and `IMP_WEIGHT` tuning

#### Full rebuild

Built on November 28 from the full developer corpus (55,393 JSON files in
`data/DEV`):

```bash
python -m src.main build --data data/ --out index/
```

| Metric | Value |
| --- | --- |
| Documents indexed | 53,782 |
| Oversized files skipped (over 5 MB) | 10 |
| Duplicate URLs skipped | 1,601 |
| Partial index files | 24 (spec needs at least 3) |
| Unique tokens | 920,139 (old index: 1,066,417) |
| Index size (`index.txt` + `offsets.tsv`) | 139,056.81 KB (old index: about 146,660 KB) |
| Build time | 157.3 s |
| Peak memory | 556.7 MB |

The 5 MB skip removed `maven-contents.txt` (89 MB, on `mondego`) and nine
`cbcl` data dumps of 5.7–82 MB. Those dumps account for most of the lost unique
tokens. `DVD.txt`, `DVD-random.txt`, and `wordlist.txt` are under 5 MB and stay
indexed. They are still the longest pages, at about 705,000 and 476,000
tokens, so length damping is what keeps them out of the top results.

#### Evaluation method

The 20 queries are in `scripts/queries.txt`: the November 26 primary set from
`QUERY_NOTES.txt`, with 10 initially poor queries and 10 controls. Each run used
the same query file and the same index. Only `IMP_WEIGHT` changed between runs.
Each run used:

```bash
python -m scripts.evaluate --index index/ --queries scripts/queries.txt \
    --top 5 --repeat 3 --label <label> --out eval/<file>.txt
```

| Run | `IMP_WEIGHT` | Output file (local only; `eval/` is ignored by Git) |
| --- | --- | --- |
| Baseline after rebuild | 1 | `eval/after-rebuild-2026-11-28.txt` |
| Candidate | 3 | `eval/imp-weight-3.txt` |
| Candidate | 4 | `eval/imp-weight-4.txt` |
| Candidate | 5 | `eval/imp-weight-5.txt` |

For every query the top 5 of two runs were placed side by side. The question
for each query was whether the page a user would want moved up, stayed, or
dropped. Weak queries should improve. Controls must not get worse.

#### Baseline after the rebuild (`IMP_WEIGHT = 1`)

The rebuild alone did not fix the weak queries, because none of them was being
hurt by an oversized page. Compared with the November 25 reference run, only
`ICS 33` changed: the real course page reached #5 under four lab schedule
sheets. The controls stayed good. Slowest median 16.6 ms; no query over 300 ms.

#### Results: weight 3 compared with weight 1

| Query | Type | Change | Verdict |
| --- | --- | --- | --- |
| cristina lopes | weak | Faculty profile #3 → #1 | Better |
| alexander ihler | weak | Bio #2 → #1; bibliography #1 → #4 | Better |
| padhraic smyth | weak | Other people's pages gone; all five are about him | Better |
| ICS 33 | weak | ICS 33 course page #5 → #1 | Better |
| undergraduate research | weak | Undergraduate research program page now #1 | Better |
| richard lathrop | weak | Homepage #3 → #2; URL copies of it fill #2–4 | Slightly better |
| david eppstein | weak | Git log files still #1–3 | Same |
| rina dechter | weak | Publication lists still on top | Same |
| software engineering | weak | All five are slides from one course | Mixed |
| graduate admissions | weak | Site map #3 → #2 | Slightly worse |
| informatics 121, machine learning symposium | control | Same pages | Same |
| computational vision, machine learning, artificial intelligence, data mining, multimedia information retrieval, computational geometry | control | Reordered, still on topic | Same |
| master of software engineering | control | #1–2 unchanged; #3–5 are copies of one grad degrees page | Slightly worse |
| machine learning repository | control | Citation policy #1 → #4 | Slightly worse |

Example, `cristina lopes`, with numbers from the index:

| Page | Length | `tf` cristina / lopes | `imp` | Score at weight 1 | Score at weight 3 |
| --- | --- | --- | --- | --- | --- |
| Another student's homepage | 1,359 | 20 / 20 | 0 | 10.51 | 10.51 |
| Her faculty profile | 654 | 4 / 9 | 2 / 2 | 10.10 | 10.55 |

The student's page repeats her name in body text, so it does not change. The
profile has her name in its title and heading, so raising the weight lifts it
above the student's page. Pages are never compared with fixed URLs: the change
helps any page that puts the query words in a title, heading, or bold text.

#### Why not weight 4 or 5

Weights 4 and 5 helped some weak queries further. All five `ICS 33` results
became course pages, Lopes's news page and Ihler's homepage entered the top 5,
and for `undergraduate research` the site map dropped from #3 to #5. They also
hurt the controls:

| Control | Weight 3 | Weights 4 and 5 |
| --- | --- | --- |
| master of software engineering | Informatics MSWE page at #2 | Drops to #5 (weight 4) or out of the top 5 (weight 5); copies of the grad degrees page take #2–4 |
| multimedia information retrieval | MARS project page #1 | A talk listing takes #1 |
| machine learning symposium | Research award news at #4 | Replaced by a publications list or news category page |
| machine learning repository (weight 5 only) | Citation policy at #4 | Replaced by an "Economic Sanctions" page |

At weight 5, `graduate admissions` puts the site map at #1. A site map has a
heading for almost every section, so a heavy heading boost lets it win many
queries.

**Decision:** keep `IMP_WEIGHT = 3`. It gives most of the weak-query gains
without hurting the controls. Data mining and the citation policy page were
checked as possible reasons to prefer 3 over 4, but they are not: data mining
is identical at 3 and 4, and the citation policy page appears in both.

#### Code and test changes

- `src/ranking.py`: `IMP_WEIGHT` 1 → 3, with comments explaining the choice.
- `tests/test_ranking.py`: `test_important_weight_starts_at_one` renamed to
  `test_important_weight_is_tuned_value`; it now expects 3. The other ranking
  tests read `IMP_WEIGHT` from the module, so they apply to any value.
- `python -m unittest discover tests`: 116 tests, OK.
- `K1` and `B` were not changed.

#### Build memory: fixes, then a second measurement

The build must use less memory than the index size on disk, about 139 MB.
The first full build peaked at 556.7 MB. A profiled rerun showed the memory
was not the posting batch: it climbed and did not fall after a flush.

| Cause | Measured cost | What changed |
| --- | --- | --- |
| `_stem_cache` kept every distinct word for the whole build | about 167 MB per million entries | `src/tokenizer.py`: the cache is cleared at 100,000 entries. Stems stay the same; common words are cached again on the next page. |
| Tokenizing a large page built a list of every word | `DVD.txt`: 18 MB → 151 MB | `count_tokens` counts each word as it is found. `extract_tokens` uses it. `tokenize` is unchanged and still serves queries. The parse tree is dropped with `soup.decompose()`. |
| The merge kept every term's offset in a list | +57 MB at the end of the merge | `IndexWriter` appends each offset to `offsets.tsv.tmp` and renames it to `offsets.tsv` only on a clean close. `abort()` deletes the temp file. |
| One batch held 500,000 `Posting` objects, and flushing built that batch again as one string | a 500,000-posting batch was about 76 MB | Batch limit is 200,000. `Posting` uses `__slots__`. Partials are written one line at a time. |

Second full build, same corpus, after these changes:

| Metric | Before | After |
| --- | --- | --- |
| Peak memory | 556.7 MB | 292.8 MB |
| Documents indexed | 53,782 | 53,782 |
| Unique tokens | 920,139 | 920,139 |
| Index size | 139,056.81 KB | 139,056.81 KB |
| Partial files | 24 | 58 |
| Build time | 157.3 s | 160.7 s |

`index.txt`, `offsets.tsv`, `doc_ids.tsv`, and `doc_lengths.tsv` are
byte-for-byte the same as the build from earlier on November 28, so ranking
does not change. `python -m unittest discover tests`: 122 tests, OK.

292.8 MB is still above 139 MB. A parse-only run, with no index kept, already
climbed past 170 MB while reading the `cbcl` data pages (gene tables, `.npy`
dumps, voila HTML). Those pages are under the 5 MB file limit, so they are
parsed, and each one allocates a large set of strings that the process does
not give back. Smaller posting batches cannot remove that. Getting under 139 MB
means not parsing those dumps. That changes which pages are indexed, so it
was not done here.

#### Remaining ranking problems

- Duplicate URLs for the same page take several slots: `/`, `/index.html`, and
  `/index` (Lathrop, grad degrees, MARS), and http with https (Malek). These
  copies have identical scores. Dropping later copies belongs in
  `src/searcher.py` and is also listed as extra credit.
- `david eppstein`: `.git/logs/` files still hold #1–3.
- `rina dechter`: publication lists still outrank a profile page.
- `graduate admissions`: the site map is #2.

### November 29: TEST.txt, README.txt, and the submission zip

`TEST.txt` is the required plain-text evaluation writeup. It lists the same
20 queries as `scripts/queries.txt`, says which 10 started poorly and why,
and records the weight-3 result for each one. It also says why weights 4 and
5 were rejected, and that the slowest of the 20 queries had a median of
16.2 ms. The common-word check (`of the and`) peaked at 54.7 ms. No query
exceeded 300 ms. Search peak memory on that index was 94.3 MB.

`README.txt` is the required plain-text instructions. It covers setup,
unzipping `developer.zip`, building with the 5 MB skip and the 200,000
posting flush, printing stats, and running a search. The search section
describes the current ranker: AND matches first, partial fill-in when fewer
than `--top` pages contain every term, damped length, and `IMP_WEIGHT = 3`.
The old `README.md` still describes milestone 2 and is not the submission file.

The zip is `../submission/assignment3-ms3.zip` (1.0 MB). It contains the
program, tests, `requirements.txt`, `README.txt`, `TEST.txt`, and `.git`.
It does not contain `index/`, `data/`, `eval/`, or `.venv/`. The teaching
assistants rebuild the index. Uploading the zip to Canvas, and the in-person
demo, are still left.

This document records Person A's corpus and HTML work, then Person B's index
construction. The tokenizer will come from a teammate's earlier assignment and
has not been added yet.

> **Update (November 6, 2026):** `src/tokenizer.py` has since been added by
> Person C, and the full build now runs end to end on a small test corpus. The
> Person A notes below were written before that. See
> [Person C — Progress and Design Notes](#person-c--progress-and-design-notes)
> at the end of this file.

## Current progress

| Task | Status | Location |
| --- | --- | --- |
| Define the document data structure | Done | `src/corpus.py` |
| Read JSON pages and assign document IDs | Done | `src/corpus.py` |
| Remove URL fragments and skip duplicate URLs | Done | `src/corpus.py` |
| Skip invalid pages and log errors | Done | `src/corpus.py` |
| Extract text and important text from HTML | Done | `src/parser.py` |
| Count total and important token occurrences | Implemented; real tokenizer integration pending | `src/parser.py` |
| Add tokenizer code | Left to teammate | Expected: `src/tokenizer.py` |
| Add automated tests | 12 tests passing | `tests/test_corpus.py`, `tests/test_parser.py`, `tests/test_pipeline.py` |
| Declare HTML parser dependency | Done | `requirements.txt` |
| Keep the local planning file out of Git | Ignore rule added; tracking removed | `.gitignore` |
| Ignore datasets, generated indexes, and Python caches | Done | `.gitignore` |

No full build on the actual dataset has been verified yet. Person B has
implemented partial index construction and the merge. The CLI and the PDF
report belong to Person C.

## Data structure: `Document`

Location: `src/corpus.py`, class `Document`.

This dataclass represents one page and has three fields:

| Field | Type | Meaning |
| --- | --- | --- |
| `doc_id` | `int` | Sequential ID starting at 0 |
| `url` | `str` | Page URL with its fragment removed |
| `html` | `str` | Content string read from the JSON file |

## Function: `iter_documents(data_dir)`

Location: `src/corpus.py`.

Signature:

```python
def iter_documents(data_dir: str) -> Iterator[Document]:
```

Recursively finds `.json` files under the given directory and yields one valid
`Document` at a time. It reads each page's `url` and `content` fields, strips the
URL fragment, skips duplicate URLs, and assigns consecutive IDs to accepted pages.

Important behavior:

- Paths are sorted before reading. IDs are reproducible for the same files and
  contents, but can change when files are added or removed.
- Fragment variants such as `page#one` and `page#two` share one document. The
  first valid page in sorted file order is kept.
- Empty HTML strings are allowed. Missing content or non-string content is rejected.
- Missing, blank, non-string, and fragment-only URLs are rejected.
- Invalid JSON, decoding errors, and file-reading errors are logged and skipped.
  Later valid pages can still be read, and skipped pages do not create ID gaps.
- A missing directory or a path that is not a directory raises `NotADirectoryError`
  when iteration begins.
- Files are read as UTF-8 with an optional BOM (`utf-8-sig`). The JSON `content`
  field is already a Unicode string, so the page's `encoding` metadata is not
  used to decode it again. Files that cannot be decoded are skipped; there is no
  fallback decoder for non-UTF-8 JSON files.
- Warning logs identify invalid files. An INFO summary reports accepted pages,
  invalid files, and duplicate URLs after the iterator is fully consumed.
  Configure logging at INFO level to see that summary. Counts are logged rather
  than returned as a separate result.
- HTML contents are read one page at a time, but the sorted file paths and the
  set of seen URLs are kept in memory.

## Function: `extract_text(html)`

Location: `src/parser.py`.

Signature:

```python
def extract_text(html: str) -> tuple[str, str]:
```

Returns `(all_text, important_text)`. Uses BeautifulSoup with Python's built-in
`html.parser`, which handles the tested plain-text and unclosed-tag inputs.

Processing steps:

1. Remove `script` and `style` elements and their contents.
2. Skip comments, declarations, and blank text nodes.
3. Add each remaining text node to the full text.
4. Also add it to important text if any ancestor is `b`, `strong`, `h1`, `h2`,
   `h3`, or `title`.
5. Join text pieces with spaces to avoid merging neighboring words.

Each text node is visited once. A word inside `<h1><strong>...</strong></h1>`
therefore appears once in important text, even though it has two important ancestors.
Title text is included in both outputs. Important text is a subset of the full text.

Example:

```python
from src.parser import extract_text

extract_text("<p>Hello</p><strong>world</strong>")
# ("Hello world", "world")
```

Empty or whitespace-only content returns `("", "")`. This function extracts text;
it does not lowercase, stem, or count words. It does not evaluate CSS visibility,
so text hidden by CSS may still be included.

## Function: `extract_tokens(html)`

Location: `src/parser.py`.

Signature:

```python
def extract_tokens(html: str) -> dict[str, tuple[int, int]]:
```

Calls `extract_text`, tokenizes the full text and important text separately, and
uses `Counter` to return:

```python
{stemmed_token: (total_frequency, important_frequency)}
```

The total already includes important occurrences. Do not add important frequency
to total frequency when building postings. A token with no important occurrences
gets an important frequency of 0.

For example, with a tokenizer that normalizes `cat` and `dog` unchanged:

```python
# HTML: <p>cat</p><strong>cat dog</strong>
# Result:
{"cat": (2, 1), "dog": (1, 1)}
```

### Tokenizer interface to confirm with the teammate

The current code expects `src/tokenizer.py` to expose:

```python
def tokenize(text: str):
    # Return an iterable of normalized, stemmed token strings.
    ...
```

The tokenizer should use alphanumeric sequences, lowercase them, apply Porter
stemming, preserve duplicate occurrences, and keep stop words. It must handle an
empty string by returning no tokens. Both calls must use the same normalization.
If the teammate's code returns a set or a frequency dictionary, adapt the interface
first: this function expects one token per occurrence.

The import happens inside `extract_tokens`, so `extract_text` can be used before
the tokenizer is added. Calling `extract_tokens` without that module currently
raises `ModuleNotFoundError`. Real stemming and end-to-end integration have not
been verified. The existing count test supplies temporary tokenizer results;
passing that test does not prove the real tokenizer is correct.

## Test functions

Tests use Python's standard-library `unittest`. Corpus tests create temporary
files and directories that are automatically cleaned up.

### `tests/test_corpus.py` — `IterDocumentsTests`

| Function | What it checks |
| --- | --- |
| `test_fragment_duplicates_keep_first_page_and_consecutive_ids` | Reads files inside a domain folder, strips fragments, keeps the first duplicate, and assigns IDs 0 and 1 without a gap. |
| `test_invalid_json_is_logged_and_skipped_without_interrupting_iteration` | Skips a broken JSON file between valid pages, records its filename in a warning, and reports one invalid file in the summary. |
| `test_invalid_page_fields_are_skipped` | Checks eight invalid record shapes or fields, then confirms a valid page with empty content is still accepted with ID 0. |
| `test_unicode_survives_invalid_file_encoding` | Preserves Unicode in UTF-8 and UTF-8-with-BOM files, skips an undecodable file, logs it, and continues with consecutive IDs. |

### `tests/test_parser.py` — `ExtractTextTests`

| Function | What it checks |
| --- | --- |
| `test_extract_tokens_counts_total_and_important_occurrences` | Uses a temporary tokenizer module to check total and important counts, plus the text passed to the tokenizer. It does not test stemming. |
| `test_nested_important_tags_count_each_occurrence_once` | Nested important tags do not duplicate text. |
| `test_unclosed_tags_preserve_text_and_importance` | Unclosed `h2` and `strong` tags still produce the expected full and important text. |
| `test_plain_text_has_no_important_text` | Plain text is preserved and important text is empty. Includes `ab12` and `3rd`, but does not test their tokenization. |
| `test_scripts_styles_and_comments_are_excluded` | Scripts, styles, and comments are excluded both outside and inside an important tag. |
| `test_empty_content_returns_empty_text` | Empty strings, whitespace, empty paragraphs, and empty important tags return two empty strings. |
| `test_each_required_tag_marks_text_as_important` | Each of `b`, `strong`, `h1`, `h2`, `h3`, and `title` contributes to important text. |

### `tests/test_pipeline.py` — `PipelineTests`

| Function | What it checks |
| --- | --- |
| `test_json_page_becomes_document_and_token_counts` | Reads a temporary JSON page from a domain folder, removes its URL fragment, extracts title and body text, filters a script, and checks final counts with a temporary tokenizer. Real tokenization and stemming remain untested. |

Run from the repository root:

```bash
python3 -m pip install -r requirements.txt
python3 -B -m unittest discover -s tests -v
```

Current result: 12 tests pass. The project uses Python 3.9+ type annotations.
BeautifulSoup is declared as `beautifulsoup4>=4.10,<5`. No external HTML parser
package is required because the code uses `html.parser`.

## Git and handoff notes

- `.gitignore` contains `/CLAUDE.md`, and that file was removed from
  Git tracking while keeping the local copy. If previously committed, old copies
  may still exist in Git history.
- `.gitignore` also excludes the root `data/` and `index/` directories,
  `__pycache__/` directories, and compiled Python files (`*.py[cod]`). Keep
  datasets and generated indexes in those root directories. Ignore rules do
  not remove files that Git already tracks.
- The indexer can consume `iter_documents`, then call `extract_tokens(doc.html)`
  after tokenizer integration. The returned tuple maps to posting fields
  `tf` (total frequency) and `imp` (important frequency).
- `doc_id` and `url` come from the `Document`. Writing `doc_ids.tsv` belongs to
  the indexer; Person A's code does not write it.

## Remaining work for Person A

1. Get the teammate's tokenizer and confirm or adapt its interface.
2. Run real tokenizer tests for stemming, repeated words, stop words, empty text,
   and alphanumeric tokens such as `ab12` and `3rd`.
3. Test the complete JSON → HTML extraction → token counts pipeline with the real
   tokenizer. The existing pipeline test uses a tokenizer substitute.
4. Try the actual dataset and check page counts, skipped-file logs, and sample
   output. Dataset extraction and a full corpus run have not been verified.
5. Hand off the working pipeline to B and C after tokenizer integration.

## Latest progress — November 6, 2026

The code and tests that can be completed independently of the teammate's
tokenizer are finished for now. There is no need to keep adding small tests
before checking the real tokenizer and dataset.

The last completed items were:

- Added ignore rules for the dataset, generated index, and Python caches, and
  checked that the rules work.
- Added `test_json_page_becomes_document_and_token_counts` in
  `tests/test_pipeline.py`. It connects JSON loading, URL cleanup, HTML text
  extraction, and word counting using a temporary tokenizer substitute.
- Ran all 12 tests successfully and checked for whitespace errors with
  `git diff --check`.
- Documented the expected tokenizer interface so the teammate can add their code.

At the latest repository check, `src/tokenizer.py` and the `data/` directory were
still missing. The last status check made no code changes. Passing the current
tests does not mean that real tokenization or a full dataset run has been verified.

The next step is to add the teammate's tokenizer as `src/tokenizer.py`, check its
`tokenize(text)` interface, and run integration tests with it. If the tokenizer
is not ready yet, the dataset can be extracted into `data/` first so corpus loading
and HTML extraction can be checked on real pages. The full Person A handoff remains
pending until these checks are complete.

## Person B — Index construction

Person B turns token counts into on-disk index files. `src/posting.py` defines
one document's counts and the text line used by every index file.
`src/indexer.py` collects those counts in memory and periodically writes a
partial file. `src/merge.py` combines the partial files into the final index.
Person C's `IndexWriter` records byte offsets while that final file is written.

The indexer does not call `extract_tokens`. The caller passes
`{term: (tf, imp)}`, so these tests do not need the missing tokenizer.

| Task | Status | Location |
| --- | --- | --- |
| Represent one document's term counts | Done | `src/posting.py` |
| Encode and decode one index line | Done | `src/posting.py` |
| Collect an inverted index in memory | Done | `src/indexer.py` |
| Flush sorted partial indexes at least three times on a large corpus | Done | `src/indexer.py` |
| Write `doc_ids.tsv` | Done | `src/indexer.py` |
| Write `doc_lengths.tsv` | Done | `src/indexer.py` |
| Flush when the in-memory posting count reaches a budget | Done | `src/indexer.py` |
| Merge partials into `index.txt` and `offsets.tsv` | Done | `src/merge.py` |
| Tests for the line format, flush, and merge | Done | `tests/test_indexer.py`, `tests/test_merge.py` |

### `src/posting.py`

`Posting` is one term's counts in one document.

| Field | Type | Meaning |
| --- | --- | --- |
| `doc_id` | `int` | Document that contained the term |
| `tf` | `int` | Total occurrences in that document |
| `imp` | `int` | Occurrences inside `b`, `strong`, `h1`, `h2`, `h3`, or `title` |

`tf` already includes the important occurrences. `imp` is stored beside it for
later ranking and is not added into `tf`.

```python
def format_line(term: str, postings: list[Posting]) -> str:
def parse_line(line: str) -> tuple[str, list[Posting]]:
```

`format_line("cat", [Posting(0, 2, 1), Posting(2, 3, 0)])` returns
`cat\t0:2:1,2:3:0\n`. `parse_line` reads that line back into the term and the
same postings. A missing term, a missing tab, or an empty posting list raises
`ValueError`.

Decision: `format_line` keeps the posting order it is given. The flush and the
merge sort by `doc_id` before calling it. The same line format is used for a
partial file and for the final `index.txt`.

### `src/indexer.py`

`Indexer(out_dir, flush_every=15000, flush_postings=500_000)` keeps three
structures in memory: a term map, `_index`, the accepted pages, `_documents`,
and a token count for each accepted page, `_token_counts`. The posting budget
and the length file are explained with the ranking choices in
[Milestone 3 — Person B: Lengths and damped ranking](#milestone-3--person-b-lengths-and-damped-ranking).

```python
def add_document(self, doc: Document, tokens: dict[str, tuple[int, int]]) -> None:
def flush(self) -> None:
```

`add_document` appends one `Posting` per token, remembers `(doc_id, url)`, and
stores the page length as the sum of `tf`. It does not write index lines. A
page with no tokens is still remembered, because Milestone 2 needs its URL,
and its length is 0. Every accepted page counts toward `flush_every`. Every
new `Posting` counts toward `flush_postings`. When either limit is reached,
`add_document` calls `flush`.

`flush` writes the current term map to `out_dir/partials/partial-000.txt`, then
`partial-001.txt`, and so on. Terms are alphabetical. Postings on a line are
ordered by `doc_id`, so a batch that received documents out of order still
produces a sorted line. After the file write succeeds, the term map is cleared.
The URL list and the token counts are kept. Each flush rewrites `doc_ids.tsv`
and `doc_lengths.tsv` from those full lists, in the order pages were added,
including pages with no tokens. A URL row is `doc_id<TAB>url`. A length row is
`doc_id<TAB>token_count`.

`postings(term)` returns the postings still in memory. `documents`,
`partial_paths`, and `flush_count` are properties, so they are read without
parentheses. `documents` and `partial_paths` return copies. There is no setter.

Decisions:

- The batch size counts documents and in-memory postings rather than measuring
  process memory. The default of 15,000 documents produces four partials for
  about 56,000 pages, which satisfies the requirement of at least three dumps.
  The posting budget of 500,000 stops one wide batch from holding millions of
  `Posting` objects. The split protects memory; one large file would fit on disk.
- An empty term map does not create a partial file, so a blank batch is not
  counted as one of those dumps. `flush()` on a new indexer creates nothing.
- A short final batch stays in memory. The caller calls `flush()` once after
  the last document.
- `partial_paths` lists the files the merge should read. `flush_count` counts
  only non-empty partials.

### `src/merge.py`

```python
def merge_partials(partial_paths: list[Path], index_dir: PathLike) -> None:
```

This reads the partial files together with `heapq.merge`, joins every partial's
postings for the same term, sorts those postings by `doc_id`, and writes one
line per term through `IndexWriter`. The writer produces `index.txt` and
`offsets.tsv`. For example, `cat` in `partial-000.txt` as documents 0 and 1,
and in `partial-001.txt` as document 3, becomes one line:
`cat	0:2:1,1:1:0,3:3:1`.

`_iter_terms` parses one partial. `_write_grouped` holds only the current
term's postings, then `_emit` writes that term before the next term starts.
Partial files are closed after the merge and are not deleted.

Decisions:

- The merge key is the term alone. When the same term appears in several
  partials, the earlier partial is emitted first. Sorting again by `doc_id`
  keeps a hand-built partial valid too.
- Only one term is held in memory, so the full index is not assembled in RAM.
- `IndexWriter` owns `index.txt` and the byte-offset table. Person B does not
  write a second copy of the final index. During search, Person C loads
  `offsets.tsv` into memory and leaves `index.txt` on disk.
- A test indexes the same four pages twice: once with `flush_every=2` and once
  in a single batch. Both merges produce the same `index.txt`, and
  `IndexReader.lookup("cat")` returns that term's three postings.

### Person B tests

| Test | What it checks |
| --- | --- |
| `tests/test_indexer.py` `InMemoryIndexTests` | `tf` is stored unchanged, later documents append in order, and a page with no tokens keeps its id and URL. |
| `tests/test_indexer.py` `PostingLineTests` | A line round-trips through `parse_line`, caller order is preserved, and an empty posting list is rejected. |
| `tests/test_indexer.py` `PartialFlushTests` | Six documents with a batch size of two produce three sorted partials, a short tail is written by an explicit flush, an empty map creates no partial file, and a posting budget flushes before the document threshold. |
| `tests/test_indexer.py` `DocumentLengthTests` | `doc_lengths.tsv` stores the sum of `tf` for every accepted page, including 0 for an empty page, and a later flush rewrites the whole file. |
| `tests/test_merge.py` `test_several_partials_match_one_single_pass_index` | Merging several partials matches one single-batch index, and the offset table can seek to `cat`. |

Run from the repository root with the command in the Person A section. Person B's
tests use the standard library and do not need BeautifulSoup. No full run on
`developer.zip` has been done. The CLI and the PDF report remain Person C's work.

---

# Person C — Progress and Design Notes

This section records the work completed for Person C: the on-disk index format,
term-offset lookup, report statistics, and the command-line entry point. It also
covers `src/tokenizer.py`, which Person C wrote so the pipeline could run end to
end.

## Current progress

| Task | Status | Location |
| --- | --- | --- |
| Write the final index and the term-offset table | Done | `src/index_io.py` |
| Look up one term's postings by seeking on disk | Done | `src/index_io.py` |
| Tests for writing and lookup | 9 tests passing | `tests/test_index_io.py` |
| Compute the report numbers | Done (no test file, by choice) | `src/stats.py` |
| CLI: `build` and `stats` commands | Done | `src/main.py` |
| Tokenizer with Porter stemming | Done | `src/tokenizer.py` |
| Declare the `nltk` dependency | Done | `requirements.txt` |
| End-to-end run on a small synthetic corpus | Passed | (scratch data, not committed) |
| Full run on `developer.zip` | Not started (dataset not unzipped yet) | — |
| `README.md` run instructions | Not started | `README.md` |
| Spot-check script | Not started | — |
| PDF report | Not started | — |

All 31 tests in the repository pass (team-wide, including Person B's indexer and
merge tests).

## On-disk index layout

Every index directory (for example `index/`) contains:

| File | Written by | Format |
| --- | --- | --- |
| `index.txt` | Merge (B) through `IndexWriter` (C) | One line per term, sorted: `term<TAB>doc_id:tf:imp,doc_id:tf:imp,...` |
| `offsets.tsv` | `IndexWriter` (C) | `term<TAB>byte offset of that term's line in index.txt` |
| `doc_ids.tsv` | Indexer (B) | `doc_id<TAB>url` |
| `doc_lengths.tsv` | Indexer (B) | `doc_id<TAB>token_count`, aligned with `doc_ids.tsv`. The count is the sum of `tf` and does not include `imp`. |
| `partials/partial-NNN.txt` | Indexer (B) | Same line format as `index.txt`, one file per flush |

The line format itself is defined once, in `posting.format_line` and
`posting.parse_line` (Person B). `index_io.py` reuses those functions.

Postings are sorted by `doc_id`. `tf` already includes important occurrences,
so `imp` is never added to `tf`.

## Module: `src/index_io.py`

Constants: `INDEX_FILE = "index.txt"`, `OFFSETS_FILE = "offsets.tsv"`,
`DOC_IDS_FILE = "doc_ids.tsv"`. Other modules import these names instead of
typing the file names again.

### Class: `IndexWriter(index_dir)`

Streams the final index to disk and records where each term's line starts.

| Method | What it does |
| --- | --- |
| `write(term, postings)` | Formats one term with `format_line` and writes it. |
| `write_line(line)` | Writes an already-formatted line (`term\t...\n`). |
| `term_count` | Number of terms written so far. |
| `close()` | Closes `index.txt` and writes `offsets.tsv`. |
| `abort()` | Closes `index.txt` without writing `offsets.tsv`. |

Use it as a context manager. Person B's `merge_partials` already does:

```python
with IndexWriter(out_dir) as writer:
    for term, postings in merged_terms:  # in sorted term order
        writer.write(term, postings)
```

Important behavior:

- Offsets are **byte** positions (the file is written in binary mode), so
  `seek()` lands on the right line even for non-ASCII terms.
- Terms must be **strictly increasing** in Python string order. A term that is
  out of order or repeated raises `ValueError`, because it means the merge has
  a bug.
- Malformed lines (no tab, no postings, missing or extra newline) raise
  `ValueError`.
- If an exception happens inside the `with` block, `offsets.tsv` is **not**
  written, so a crashed build never looks complete.

### Function: `load_offsets(index_dir) -> dict[str, int]`

Reads `offsets.tsv` into a dictionary from term to byte offset. This table is
the only part of the index held in memory during search. The posting lists stay
on disk, as the developer option requires.

### Class: `IndexReader(index_dir)`

Loads the offset table once and keeps `index.txt` open for repeated queries
(M2/M3).

| Method | What it does |
| --- | --- |
| `lookup(term)` | Seeks to the term's line, parses only that line, returns `list[Posting]`. Returns `[]` for a missing term. |
| `document_frequency(term)` | Length of the posting list (for idf in M2/M3). |
| `term in reader` | Whether the term is in the index. |
| `len(reader)` | Number of unique terms. |
| `close()` | Closes the file. Also works as a context manager. |

`lookup` expects a term that is already stemmed, so queries must go through
`tokenize` first. It also checks that the line it reads belongs to the
requested term. If `offsets.tsv` is from a different build, it raises
`ValueError` instead of returning the wrong postings.

### Function: `lookup(term, index_dir)`

One-off helper for scripts and debugging. It reloads the offset table on every
call, so search code should keep an `IndexReader` open instead.

### Tests: `tests/test_index_io.py`

| Function | What it checks |
| --- | --- |
| `test_writes_sorted_lines_and_offset_table` | One line per term; every offset points at the start of its term's line. |
| `test_write_line_accepts_preformatted_lines` | `write_line` works and the result can be looked up. |
| `test_rejects_out_of_order_and_duplicate_terms` | Unsorted and repeated terms raise `ValueError`. |
| `test_rejects_malformed_lines` | Missing tab, missing newline, empty term, or two lines in one call raise `ValueError`. |
| `test_no_offset_table_when_build_fails` | An exception inside the `with` block leaves no `offsets.tsv`. |
| `test_lookup_first_middle_last_and_non_ascii_terms` | Every term (including `café`) returns its own postings, reading forwards and backwards. |
| `test_missing_term_returns_empty_list` | Missing terms return `[]`; `in` works. |
| `test_document_frequency_is_posting_list_length` | Document frequency equals posting-list length. |
| `test_stale_offset_table_is_detected` | An offset that points at the wrong line raises `ValueError`. |

## Module: `src/stats.py`

Computes the Milestone 1 report numbers from a finished index directory.

| Function | Returns |
| --- | --- |
| `count_lines(path)` | Number of non-empty lines, read one line at a time. |
| `file_size_kb(path)` | Size of one file in KB. |
| `count_documents(index_dir)` | Lines in `doc_ids.tsv`. |
| `count_unique_tokens(index_dir)` | Lines in `index.txt` (one per term). |
| `index_size_kb(index_dir)` | Size of `index.txt` + `offsets.tsv` in KB. |
| `compute_stats(index_dir)` | An `IndexStats` dataclass with all of the numbers. |
| `format_stats(stats)` | The report table as text (also valid Markdown). |

How the numbers are measured (state this in the report):

- **Index size** = `index.txt` + `offsets.tsv`. `doc_ids.tsv` is shown on its
  own line and **not** added to the index size. Partial files are never counted.
- **1 KB = 1024 bytes.**
- `compute_stats` raises `FileNotFoundError` if a file is missing, and
  `ValueError` if `offsets.tsv` and `index.txt` have a different number of terms
  (they would come from different builds).

`IndexStats` uses plain fields only (`documents`, `unique_tokens`, `index_kb`,
`offsets_kb`, `total_index_kb`, `doc_ids_kb`); no `@property`.

## Module: `src/main.py`

Run from the repository root, inside the virtual environment:

```bash
source .venv/bin/activate
python -m src.main build --data data/ --out index/ [--flush-every 15000]
python -m src.main stats --index index/
```

`build` runs the whole pipeline:

1. `iter_documents` reads each JSON page (A).
2. `extract_tokens` turns the page into `{term: (tf, imp)}` (A + tokenizer).
3. `Indexer.add_document` collects postings and flushes a sorted partial file
   every `--flush-every` documents or every 500,000 postings (B).
4. `Indexer.flush()` saves the last batch, `doc_ids.tsv`, and `doc_lengths.tsv` (B).
5. `merge_partials` merges the partials into `index.txt` + `offsets.tsv` (B,
   through `IndexWriter`).
6. Prints a summary and the stats table.

The summary includes documents indexed, documents skipped, number of partial
files, merge time, total build time, and peak memory (from `resource.getrusage`;
converted from bytes on macOS and from KB on Linux). A page whose parsing raises
an exception is logged, counted as skipped, and does not stop the build. A
warning is printed if fewer than 3 partial files were written.

With the default `--flush-every 15000`, about 55,000 documents should give 4
partial files.

`stats` prints the report table for an index that was already built and exits
with a clear message if files are missing.

Known issue: `check_required_modules()` is meant to stop the build with a
friendly message if `src/tokenizer.py` or `src/merge.py` is missing. For the
tokenizer it catches `ModuleNotFoundError`, but Python raises `ImportError`
there, so a missing tokenizer produces a traceback instead. Both files exist
now, so this does not affect current runs.

## Module: `src/tokenizer.py`

Signature, matching what `parser.extract_tokens` already calls:

```python
def tokenize(text: str) -> list[str]:
```

Rules:

- Lowercase the text, then take every run of `[a-z0-9]+` as a token. All other
  characters separate tokens, including apostrophes, hyphens, and non-ASCII
  letters.
- Porter-stem each token with nltk `PorterStemmer`.
- Keep stop words and keep duplicates (one token per occurrence).
- Empty or `None` text returns `[]`.
- A dictionary caches each word's stem so it is computed only once.

Examples:

```python
tokenize("Running dogs ran 3rd ab12 the e-mail Café MACHINE learning don't")
# ['run', 'dog', 'ran', '3rd', 'ab12', 'the', 'e', 'mail', 'caf', 'machin', 'learn', 'don', 't']
```

Team decision needed before the full build: non-ASCII letters split words
(`café` becomes `caf`). This follows the spec's "alphanumeric" wording
literally. If the team wants to keep Unicode letters, change `TOKEN_RE` before
building, since queries must use the same rule.

The search component (M2/M3) must call this same `tokenize` on queries.

`requirements.txt` now also contains `nltk>=3.8,<4`. Every team member must run
`pip install -r requirements.txt` again.

## End-to-end check on a synthetic corpus

The real dataset is not unzipped yet, so the pipeline was checked on 11 made-up
JSON files in 2 domain folders, built with `--flush-every 3`. The corpus
contained broken HTML, a plain-text page, an empty page, a `<script>` block, a
broken JSON file, and two URLs that differ only by fragment.

Results:

- 9 documents indexed. The broken JSON file and the duplicate-fragment URL were
  skipped and logged by `iter_documents`.
- 3 partial files were written and merged into `index.txt` with `offsets.tsv`.
- Terms that appear in several partials were merged correctly (for example
  `learn` from documents 0 and 5, `machin` from documents 0 and 8).
- Postings were checked by hand against the pages, for example:
  - `learn`: document 0 has `tf=2, imp=1` (once in `<title>`); document 5 has
    `tf=3`, with the `<script>` text excluded.
  - `acm`: `imp=1` both inside an unclosed `<strong>` and inside `<h2>`.
  - Stop words `the`, `of`, `and` are indexed. `don't` becomes `don`, `t`.
  - The empty page is still listed in `doc_ids.tsv`.
- `python -m src.main stats` reported 9 documents and 27 unique tokens.

## Git and handoff notes

- `src/main.py`, `src/tokenizer.py`, and the `requirements.txt` change were not
  yet committed at the time of writing.
- `.venv/` is not shown by `git status`, so it is not at risk of being committed.
- Person A owns `tokenizer.py` in the original plan. Tell Person A it now exists
  so they do not write a second one, and so they can update their notes and add
  real tokenizer tests.
- Run `git pull --rebase` (or set `git config pull.rebase true`) to avoid the
  "divergent branches" error when a teammate pushes while you have local
  commits.

## Remaining work for Person C

1. Commit and push `main.py`, `tokenizer.py`, and `requirements.txt`.
2. Unzip `developer.zip` into `data/` and run the full build. Record build time,
   number of partial files, peak memory, and skipped documents.
3. Check that the numbers are plausible: about 55,000 documents and a few hundred
   thousand to a few million unique tokens.
4. Write a spot-check script: for 5–10 terms, recount occurrences independently
   and compare with `IndexReader.lookup`.
5. Replace `README.md` with setup, build, stats, and test instructions.
6. Write the one-page PDF report: team names, the three required numbers, and
   the extras (partial files, build time, how size was measured, skipped
   documents).
