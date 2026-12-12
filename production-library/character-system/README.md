# Character System v1

Character records define reusable identity, visual style, primary asset references, optional expression assets and scene-role eligibility.

Every primary/expression reference must resolve to an Asset Library record with role `character`. Rejected assets are blocked. Pending rights remain pending and do not become commercial approvals.

## Usage
```sh
node production-library/character-system/validate-character.js production-library/character-system/fixtures/character-manifest.v1.json production-library/character-background-fixtures/asset-manifest.v1.json
node production-library/character-system/test-character.js
```

No character art is generated or animated by this contract.
