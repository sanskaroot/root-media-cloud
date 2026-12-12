# Asset Library Registry v1

A provenance-first metadata registry for production assets. It stores IDs, roles, media types, checksums, source references, license identifiers, attribution and explicit rights-review state.

## Usage
```sh
node production-library/asset-library/validate-manifest.js production-library/asset-library/fixtures/manifest.v1.json
node production-library/asset-library/test-manifest.js
```

## Safety rules
- A file checksum is verified against exact bytes when `asset_path` is provided.
- Relative asset paths cannot escape the manifest's fixture/base directory.
- Source provenance and a license identifier are mandatory.
- Commercial use and redistribution require `rights_review_status: approved`.
- Third-party assets require attribution. The registry is not a substitute for legal review.
- Pending/rejected assets remain recorded but cannot be marked for commercial use or redistribution.

## Ownership
This component owns metadata, checksums, provenance and rights status only. Character/Background engines may consume registry references later; this batch does not generate or render assets.
