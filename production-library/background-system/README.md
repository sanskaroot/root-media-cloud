# Background System v1

Background records define environment identity and ordered background asset layers with bounded parallax metadata.

Every layer reference must resolve to an Asset Library record with role `background`. Layer orders must be contiguous and unique; parallax factors are bounded to 0..1. Rejected assets are blocked.

## Usage
```sh
node production-library/background-system/validate-background.js production-library/background-system/fixtures/background-manifest.v1.json production-library/character-background-fixtures/asset-manifest.v1.json
node production-library/background-system/test-background.js
```

No environment art is generated or rendered by this contract.
