CS 121 Assignment 3 — Search Engine

A search engine for the UCI ICS web pages (developer corpus, about 55,000
pages), written from scratch in Python. No indexing libraries and no
databases: the index is a set of plain files on disk.

Two programs:

  build    read the pages and write an inverted index
  search   a console prompt that answers queries from that index

Run every command from the repository root, the folder that contains this
file.


Requirements
------------
Python 3.9 or newer.
Packages in requirements.txt: BeautifulSoup for HTML, nltk for Porter
stemming.


Setup
-----
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

On Windows the activate command is: .venv\Scripts\activate
Activate the virtual environment again in every new terminal.


Data
----
Unzip developer.zip. It contains a DEV folder with one subfolder per domain
and one JSON file per page. Each file has url, content, and encoding.

Unzip it into data/ inside the repository:

  unzip developer.zip -d data/

data/ is not part of the submission. You can also leave the corpus somewhere
else and pass that folder to --data. The build looks for JSON files in all
subfolders, so either data/ or data/DEV works.


1. Build the index
------------------
python -m src.main build --data data/ --out index/

--data is the folder of JSON pages, for example ~/Downloads/DEV.
--out is the folder the index is written to.
--flush-every N is how many documents are indexed before a partial index is
written. The default is 15000. A batch is also written when it reaches
200,000 postings, so the developer corpus produces more than three partial
files. On our machine the full build took about 161 seconds and wrote 58
partial files.

What the build does:

1. Read each page, drop the URL fragment (#...), and skip duplicate URLs.
   Broken JSON and broken HTML are logged and skipped.
2. Skip a file larger than 5 MB before opening it. These are data dumps,
   not useful results. The run logs each skipped file.
3. Extract text from the HTML. Script and style contents are removed.
   Words in title, h1-h3, b, and strong are also counted as important.
4. Split the text into alphanumeric tokens, lowercase them, and Porter-stem
   them. Stop words such as "of" and "the" are kept.
5. Write sorted partial indexes, then merge them into one index.

The build prints pages indexed and skipped, the number of partial files,
build time, peak memory, and the report numbers. On the developer corpus we
indexed 53,782 documents, skipped 10 oversized files and 1,601 duplicate
URLs, and got 920,139 unique tokens. index.txt plus offsets.tsv was
139,057 KB. Peak build memory on our machine was 292.8 MB.

Files written in index/ (do not submit this folder):

  index.txt              one line per term, sorted:
                         term<TAB>doc_id:tf:imp,doc_id:tf:imp,...
  offsets.tsv            term<TAB>byte offset of that line in index.txt
  doc_ids.tsv            doc_id<TAB>url
  doc_lengths.tsv        doc_id<TAB>token count, used when ranking
  partials/partial-NNN.txt
                         the partial indexes written during the build

In a posting, tf is how many times the term appears on the page, and imp is
how many of those occurrences are in important tags. imp is already included
in tf.


2. Print the index statistics
-----------------------------
python -m src.main stats --index index/

Prints the number of indexed documents, the number of unique tokens, and
the index size on disk in KB. The size counts index.txt plus offsets.tsv
(1 KB = 1024 bytes). doc_ids.tsv is listed separately. Partial files are
not counted.


3. Search
---------
python -m src.main search --index index/ --top 5

Type a query at the Search> prompt and press Enter. Type quit or exit, or
press Ctrl-D, to leave. --top is how many results to show. The default is 5.

Example (the URLs depend on the index):

  Search ready. Type a query, or quit/exit to leave.
  Search> machine learning
  Matches: 4,198 | Search time: 6.70 ms
  1. https://cml.ics.uci.edu/2018/03/workshop-for-the-philosophy-of-machine-learning/ (score: 3.6936)
  2. https://cml.ics.uci.edu/2006/10/2006_cmlnips/ (score: 3.6919)

  Search> quit
  Goodbye.

How a query is answered:

1. The query goes through the same tokenizer as the pages: lowercase, split
   on non-alphanumeric characters, Porter stem. "ACM" and "acm" match.
   Repeated words count once. Stop words are kept, so "of" in
   "master of software engineering" is a real query term.
2. Pages that contain every query term come first. If fewer than --top
   pages contain all of the terms, the remaining slots are filled from
   pages that contain the most of the terms. The "Matches" number counts
   only the pages that contain every term.
3. For each term, only that term's line is read from index.txt. The offset
   comes from offsets.tsv. The shortest posting list is read first. The
   full index is never loaded.
4. Pages are ranked by a damped tf-idf score. A word in the title, a
   heading, or bold text counts three times more than the same word in the
   body (IMP_WEIGHT = 3). A page longer than average gets less credit for
   repeating a word, and extra repetitions level off, so a long dump does
   not win on raw counts. Ties go to the smaller document id.

Search keeps a sparse offset table (every 100th term), the doc-id-to-URL
list, and the page lengths in memory. Posting lists stay on disk. On our
machine, opening the index and running the report queries peaked at 94.3 MB,
below the index.


4. Other commands
-----------------
Statistics, as above:

  python -m src.main stats --index index/

Memory and speed of search:

  python -m scripts.measure_search --index index/

This runs cristina lopes, machine learning, ACM, and
master of software engineering, plus common-word queries, and reports peak
memory and time. Options: --repeat N (default 5), --top K, and
--no-worst-case to skip the common-word queries.

Run the saved evaluation queries (one query per line; lines starting with #
are ignored):

  python -m scripts.evaluate --index index/ --queries scripts/queries.txt --top 5 --repeat 3

Tests, which build small indexes in temporary folders and do not need the
corpus:

  python -m unittest discover -s tests -v


Project layout
--------------
src/corpus.py        read JSON pages, strip URL fragments, assign doc ids
src/parser.py        HTML to text and important-text counts
src/tokenizer.py     alphanumeric tokens, lowercase, Porter stemming
src/posting.py       Posting(doc_id, tf, imp) and the index line format
src/indexer.py       in-memory index, flushed to sorted partial files
src/merge.py         merge partial files into the final index
src/index_io.py      write index.txt and offsets.tsv; seek-based lookup
src/stats.py         report numbers (documents, unique tokens, size)
src/query.py         query text to stemmed, deduplicated terms
src/retrieval.py     AND of doc-id-sorted posting lists
src/ranking.py       damped tf-idf, important-text boost, top k
src/searcher.py      query, postings from disk, AND, rank, URLs
src/search_cli.py    console search prompt
src/main.py          command line: build, stats, search
scripts/measure_search.py    memory and speed
scripts/evaluate.py          run a query file and print the top results
scripts/queries.txt          the 20 evaluation queries
tests/               unit and end-to-end tests
