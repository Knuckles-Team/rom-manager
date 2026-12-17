# Usage

!!! warning "Back up your ROMs first"
    Conversion and the `--delete` / `clean_origin_files` options are destructive
    to source files.

## CLI

```bash
rom-manager --directory "/games/PSX/" --iso chd --verbose
```

| Flag | Long | Description |
|------|------|-------------|
| `-c` | `--cpu-count` | Limit max CPUs for parallel processing |
| `-d` | `--directory` | Directory to process ROMs |
| `-i` | `--iso` | Conversion target: `rvz` or `chd` |
| `-f` | `--force` | Force overwrite of existing `.chd` files |
| `-v` | `--verbose` | Display all output messages |
| `-x` | `--delete` | Delete original files after processing |

## Python API (local facade)

```python
from rom_manager.api_client import Api

api = Api(directory="/games/PSX/", iso_type="chd")
result = api.convert()                       # full pipeline over the directory
print(result["storage_delta_gb"])

api.lookup_game_code("SLUS-00594")           # {'code': ..., 'name': ...}
api.list_game_codes(prefix="SLUS")           # filtered registry
```

## MCP tools

The MCP server exposes two action-routed tools. Pass an `action` and a
`params_json` JSON string.

```jsonc
// conversion tool
{ "action": "convert", "params_json": "{\"directory\": \"/games/PSX/\", \"iso_type\": \"chd\"}" }
{ "action": "generate_cue", "params_json": "{\"directory\": \"/games/PSX/Game/\"}" }

// game-codes tool
{ "action": "lookup", "params_json": "{\"code\": \"SLUS-00594\"}" }
{ "action": "list",   "params_json": "{\"prefix\": \"SLUS\"}" }
{ "action": "rename", "params_json": "{\"file\": \"/games/PSX/SLUS-00594.cue\"}" }
```

Run the server:

```bash
rom-manager-mcp                                              # stdio
rom-manager-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

## RomM web library

The same `rom-manager` command manages a running [RomM](https://romm.app) server.
Set `ROMM_URL` and credentials (see [Configuration](configuration.md#romm-library-settings)),
then run `rom-manager <resource> <action> [positionals] [--flag value ...]`:

```bash
rom-manager roms list --platform_ids 7 --limit 50   # list/search ROMs
rom-manager roms get 123                             # positional id
rom-manager platforms list
rom-manager saves add --rom_id 5 --file_path ./game.srm
rom-manager tasks run scan                           # trigger a library scan
rom-manager stats                                    # server statistics
```

Resources are `roms`, `platforms`, `collections`, `saves`, `states`,
`screenshots`, `firmware`, `users`, `tasks`, `search`, `config`, `feeds`,
`devices` and `system`, plus the shortcuts `stats`, `heartbeat`, `login`,
`logout` and `auth`. Resource and action names map 1:1 to `RommApi` methods, the
same table the MCP tools use. The on-disk converter is reachable with bare flags
(as above) or through the explicit `rom-manager convert ...` alias. From Python,
`rom_manager.get_romm_client()` returns a `RommApi`.
