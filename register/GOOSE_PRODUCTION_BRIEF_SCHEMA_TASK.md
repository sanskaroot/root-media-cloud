# Scoped Goose Task — Production Brief Schema v1

## Objective
Create exactly one file: `schemas/production_brief.schema.json`. This is the first reusable data contract for Sanskaroot Production House. Do not edit any other file.

## Required schema
Use JSON Schema Draft 2020-12. Root type must be object and `additionalProperties` must be false. Include these required properties:
- `schema_version`: string, const `1.0.0`.
- `channel`: string, initially enum `sanskar-root-kids`, `suraj-singh-gyaan`.
- `audience`: object with integer `age_min` and `age_max`, both 0–18, age_min <= age_max is documented in description.
- `language`: string enum `hi-IN`, `en-IN`.
- `target_duration_seconds`: integer 15–900.
- `topic`: string 3–160 chars.
- `learning_goal`: string 3–240 chars.
- `tone`: enum `warm`, `playful`, `calm`, `adventurous`, `educational`.
- `prohibited_content`: array of strings, max 20 items, each max 120 chars.
- `rights_declaration`: object with boolean `script_is_original`, boolean `all_assets_rights_cleared`, and string `notes` (max 1000 chars).
- `approval_state`: enum `draft`, `pending_review`, `approved`.

Each nested object must set `additionalProperties:false` and declare its required fields. Add clear descriptions. No remote `$ref`, no examples containing real personal data, no credentials, no network references except the fixed JSON Schema meta-schema URI.

## Output and safety
The only write tool creates the fixed file once. Do not request paths or write additional files. No shell, commands, network, Git, GitHub, deployment or publishing. After writing, call the validator. Report completion only if it passes.


## Tool-call formatting guidance
Call `write_task_output` with one structured JSON object argument named `schema` containing the complete schema object. Do not stringify the schema and do not send a large escaped JSON string. The MCP server serializes the object safely to the fixed output file.


## Structured writer interface implementation
The MCP `write_task_output` tool now accepts a structured object argument named `schema`. The server serializes it to JSON internally before applying the existing strict schema, secret, size, fixed-path and create-once checks. Do not send a `content` string.
