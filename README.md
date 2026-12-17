# Rom Manager

[Pages](https://knuckles-team.github.io/rom-manager/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=rom-manager) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/rom-manager)](https://pypi.org/project/rom-manager/) [![License](https://img.shields.io/pypi/l/rom-manager)](LICENSE) [![CI](https://github.com/Knuckles-Team/rom-manager/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/rom-manager/actions/workflows/connector.yml)

Convert disc images to CHD or RVZ and tidy ROM files on disk, and run a RomM game library: ROMs, platforms, collections, saves, firmware and users.

## What you can ask

- Convert every .iso in my PlayStation folder to CHD and tell me how much space it saved.
- Which games in my RomM library are missing a cover, and which ROMs fail their checksum?
- Download the latest save for Chrono Trigger and list the save states on my handheld.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Rom Manager tools")`. Arbora serves this connector as the fleet server `rom-manager`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `rom-manager`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install rom-manager
ROMM_URL=https://romm.example.com ROMM_USERNAME=admin ROMM_PASSWORD=your-password rom-manager --transport stdio
```

## Example

Lists the platforms configured in your RomM library; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "rom-manager",
        "tool": "romm_list_platforms",
        "arguments": {},
    },
)
```

## Tools by purpose

138 tools; 75 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Convert and tidy ROM files | Convert disc images to CHD or RVZ, generate missing cue sheets, rename files by game code and look codes up. | `rom_manager_convert`, `rom_manager_generate_cue`, `rom_manager_process_directory`, `rom_manager_process_file`, `rom_manager_rename_by_game_code` |
| ROMs | List, search, read, upload, edit and delete ROMs, look them up by hash and check their checksums. | `romm_add_rom`, `romm_delete_roms`, `romm_update_rom`, `romm_update_rom_user` |
| Downloads | Download ROMs, ROM files and raw assets to a folder, or check their size without downloading. | none |
| Notes and manuals | Add, list, change and delete notes and manuals attached to a ROM. | `romm_add_rom_manuals`, `romm_create_rom_note`, `romm_delete_rom_manuals`, `romm_delete_rom_note`, `romm_update_rom_note` |
| Platforms | List, create, change and delete platforms, bind folders to them and run the first-run library setup. | `romm_add_platform`, `romm_add_platform_binding`, `romm_add_platform_version`, `romm_create_setup_platforms`, `romm_delete_platform`, `romm_delete_platform_binding`, `romm_delete_platform_version`, `romm_update_platform` |
| Collections | List, create, change and delete collections, smart collections and virtual collections. | `romm_add_collection`, `romm_add_smart_collection`, `romm_delete_collection`, `romm_delete_smart_collection`, `romm_update_collection`, `romm_update_smart_collection` |
| Saves and states | Upload, download, list, change, track and delete game saves and emulator save-states, and add screenshots. | `romm_add_save`, `romm_add_screenshot`, `romm_add_state`, `romm_confirm_save_download`, `romm_delete_saves`, `romm_delete_states`, `romm_track_save`, `romm_untrack_save`, `romm_update_save`, `romm_update_state` |
| Firmware | List, upload, download and delete platform firmware files. | `romm_add_firmware`, `romm_delete_firmware` |
| Devices and netplay | Register, list, change and delete devices and list active netplay rooms. | `romm_delete_device`, `romm_register_device`, `romm_update_device` |
| Users and sign-in | List, create, change and delete users, sign in and out, handle invites, password resets and OpenID, and refresh RetroAchievements. | `romm_add_user`, `romm_create_invite_link`, `romm_create_token`, `romm_delete_user`, `romm_forgot_password`, `romm_login`, `romm_login_via_openid`, `romm_logout`, `romm_oauth_openid`, `romm_refresh_retro_achievements`, `romm_register_user_from_invite`, `romm_reset_password`, `romm_update_user` |
| Server status and tasks | Read statistics, configuration and health, change filesystem exclusions, and list, run and follow background tasks. | `romm_add_exclusion`, `romm_delete_exclusion`, `romm_run_all_tasks`, `romm_run_task` |
| Console download feeds | Produce the library feeds that homebrew installers on consoles read, and export an EmulationStation gamelist. | none |
| Knowledge graph | Load ROMs, platforms and collections into the knowledge graph as typed nodes. | `rom_ingest_collections`, `rom_ingest_platforms`, `rom_ingest_roms` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `ROMM_URL` | yes | The address of your RomM server. |
| `ROMM_USERNAME` | yes | The RomM user the connector signs in as. |
| `ROMM_PASSWORD` | yes | The password of that user. |
| `ROMM_TOKEN` | no | A ready-made access token, used instead of the user name and password. |
| `ROMM_AUTH_MODE` | no | basic (the default) or oauth. |
| `ROM_DIRECTORY` | no | The folder the conversion tools work in by default. |
| `ROM_ISO_TYPE` | no | Output format of conversions; chd is the default. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
