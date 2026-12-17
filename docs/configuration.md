# Configuration, trust, and privacy

This page is the operator contract for `rom-manager`. Package-specific endpoint,
authentication, tool-toggle, and model settings remain documented in the
repository README and the installed command's `--help` output. Runtime values
must be injected by the launcher; they do not belong in source, packaged skill
content, traces, or generated reports.

## Capability configuration

The current capability surface is defined by three versioned artifacts:

- the action-routed MCP tools described in the README and `docs/usage.md`;
- the compact canonical skill plus any specialist `WORKFLOW.md` procedures;
- `connector_manifest.yml` and its ontology, mappings, shapes, fixtures,
  migrations, tool-schema fingerprints, and certification metadata.

Treat those artifacts as a unit during release and deployment. Do not enable a
skill whose certification or tool-schema fingerprint does not match the
installed package. Use the compact/intent-oriented tool surface for delegated
agents; expose verbose per-operation tools only for compatibility or debugging.

## Runtime values and secrets

- Supply service endpoints, tenant identifiers, credentials, and model keys
  through environment variables or a mounted secret provider.
- Use non-personal agent aliases and opaque tenant/correlation identifiers.
- Keep developer directories, workstation names, and deployment hostnames out
  of checked-in configuration.
- Bind network transports to an explicitly chosen interface and require the
  deployment's MCP authentication policy before accepting remote traffic.
- Enable optional agent, embedding, evolution, or observability features only
  when their dependencies and backends are configured and healthy.

The checked-in examples use `localhost` for loopback-only development and
`example.invalid` for replaceable network endpoints. Neither value is a
production default.

## TLS trust

Certificate verification is required. For a private certificate authority,
mount a PEM bundle containing the required intermediate and root certificates,
then configure the client environment with `SSL_CERT_FILE` and, for
Requests-compatible clients, `REQUESTS_CA_BUNDLE`. When `uvx` must use the
native platform trust store while resolving packages, set `UV_NATIVE_TLS=true`.

Do not disable verification to work around an incomplete server chain. Keep CA
bundle locations environment-configured and stable for the runtime; never embed
a workstation path or certificate material in MCP configuration.

## Privacy and data governance

The default observability posture is metadata-only. Do not persist prompts,
message bodies, tool inputs/results, document content, raw traces, credentials,
local paths, hostnames, or personal identity unless an approved data contract
explicitly requires it. Keep Langfuse or OTLP content capture disabled unless a
reviewed retention and access policy authorizes it.

When connector ingestion is enabled, each change must carry tenant, ACL,
classification, retention, provenance, and checkpoint/delta metadata. Reject or
quarantine records that cannot satisfy that contract; never silently widen a
tenant scope. Logs and reports should contain counts, status, and opaque
references only.

## Deployment verification

1. Validate the capability bundle and skill metadata against the installed tool
   schemas.
2. Confirm required secrets are present without printing their values.
3. Check the complete TLS chain with certificate verification enabled.
4. Exercise health/readiness and one least-privilege read operation.
5. Confirm traces arrive under the expected opaque tenant/run identifiers and
   contain no captured content.
6. Record only sanitized pass/fail evidence and version identifiers.

## Conversion settings

The local conversion pipeline needs no service URL or credentials.

| Variable | Default | Meaning |
|----------|---------|---------|
| `ROM_DIRECTORY` | current directory | Directory of ROMs to process when none is given |
| `ROM_ISO_TYPE` | `chd` | Conversion target: `chd` (`chdman`) or `rvz` (`dolphin-tool`) |
| `ROM_VERBOSE` | `False` | Verbose conversion output |
| `ROM_FORCE` | `False` | Overwrite existing converted files |

CPU count and "delete originals" are CLI flags (`--cpu-count`, `--delete`) and
MCP action parameters (`cpu_count`, `clean_origin_files`), not environment
variables.

## RomM library settings

Needed only for the RomM commands and `romm_*` tools.

| Variable | Default | Meaning |
|----------|---------|---------|
| `ROMM_URL` | _(required)_ | Base URL of the RomM instance (`ROMM_HOST` is read as an alias) |
| `ROMM_USERNAME` / `ROMM_PASSWORD` | _(unset)_ | Basic or OAuth password-grant credentials |
| `ROMM_TOKEN` | _(unset)_ | Pre-minted bearer token; takes precedence over username and password |
| `ROMM_AUTH_MODE` | `basic` | `basic` (no expiry) or `oauth` (password grant, refreshed automatically after a 401) |
| `ROMM_SCOPES` | RomM read and write set | Space-separated OAuth scopes requested when minting a token |
| `ROMM_TLS_PROFILE` | _(unset)_ | Named TLS profile for private PKI, mTLS or proxy policy; verification is mandatory |
| `AUDIENCE` | `ROMM_URL` | Token-exchange audience, used only when OIDC delegation (RFC 8693) is enabled and no `ROMM_TOKEN` is set |
| `DELEGATED_SCOPES` | `roms.read` | Scopes requested for the delegated token |
