# Mint-Up | HW2 server

Standalone search and persistence component for Python 3.11+ with requests. No sensor driver or notebook interface is needed. From this directory, run `python -B -m unittest test_backend` for offline checks. For a local search, call `backend.source_trace("mint rust")` after importing backend.

The 97 selected terms link to 11 publications. index.json stores term and DocIDs. evidence.json records title and abstract offsets. SOURCES.md maps IDs to publications. Retrieval uses matched terms with inverse document frequency, optional species filtering and short excerpt matches. Numeric citation checks cannot establish factual accuracy.

The optional chat and Firebase paths are off by default. They require an authorized environment and explicit opt-in. The persistence function expects validated, authorized sensor readings. No live data, tokens or account configuration are included. This AI-assisted component is separate from the integrated application.
