# Obsidian Concept Sync

The private Obsidian vault remains in iCloud. Only Markdown files under
`20. Concept` are generated into the public Jekyll `_concepts` collection.

## Manual sync

```sh
python3 scripts/sync_obsidian_concepts.py
```

The script converts links between public Concept notes. Links to notes outside
the Concept folder are rendered as plain text so private paths are not exposed.
Manual runs only update local generated files.

For safety, an unexpectedly empty iCloud directory does not remove all public
concepts. If the source was intentionally emptied, run once with
`--allow-empty`.

## Automatic sync

macOS runs `com.kyungmin.obsidian-concept-sync` when the Concept directory
changes and at least every five minutes while the Mac is awake. Automatic runs
use `--publish`, so generated Concept changes are committed and pushed to
`origin/main`. Logs are in:

- `~/Library/Logs/obsidian-concept-sync.log`
- `~/Library/Logs/obsidian-concept-sync.error.log`

Review generated changes before publishing:

```sh
git status --short
git diff -- _concepts .concept-sync-manifest.json
```
