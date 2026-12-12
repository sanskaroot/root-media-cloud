# Film Studio Research Adapters — Batch 2

## Current scope
- OpenAlex public works metadata search.
- Crossref public REST metadata search.
- Wikimedia search as discovery/reference only.
- Stable source IDs, URL normalization, DOI/URL deduplication and source provenance.\n- Claim audit requires five unique sources, resolves every sourceRef, updates reciprocal source.claimIds/crossCheckRefs, and requires high-confidence claims to cite two distinct publishers.
- Research remains PARTIAL until claims are extracted, cross-checked and linked; metadata search alone is not a completed research stage.

## CLI
```sh
node src/research/run-research.js films/<film-id>/film.json
```

The CLI validates the input film, calls only the three allowlisted HTTPS provider hosts, stores normalized source candidates in canonical film.json, increments the content revision and invalidates downstream approvals. It writes a derived research-report.json beside the film for diagnostics.

## Safety
- No arbitrary source URL fetching, user-controlled hostnames, credentials, paid APIs or email identifiers.
- One provider request at a time, timeout, response-size limit, bounded retry/backoff and JSON content-type checks.
- OpenAlex/Crossref return metadata; abstracts are not copied into the film.
- Wikipedia is a discovery source only. Follow references to primary/academic sources.
- Tests use mocked provider responses; live API availability is tested separately by manual workflow dispatch.
