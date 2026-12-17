"""What Rom Manager provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Convert disc images to CHD or RVZ and tidy ROM files on disk, "
        "and run a RomM game library: ROMs, platforms, collections, saves, firmware and users."
    ),
    asks=(
        "Convert every .iso in my PlayStation folder to CHD and tell me how much space it saved.",
        "Which games in my RomM library are missing a cover, and which ROMs fail their checksum?",
        "Download the latest save for Chrono Trigger and list the save states on my handheld.",
    ),
    example=ProfileExample(
        tool="romm_list_platforms",
        arguments={},
        text="Lists the platforms configured in your RomM library; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Convert and tidy ROM files",
            can_do="Convert disc images to CHD or RVZ, generate missing cue sheets, rename files by game code and look codes up.",
            tools=("rom_manager_*",),
        ),
        ProfilePurpose(
            purpose="ROMs",
            can_do="List, search, read, upload, edit and delete ROMs, look them up by hash and check their checksums.",
            tools=(
                "romm_list_roms",
                "romm_get_rom",
                "romm_get_rom_by_*",
                "romm_get_rom_checksum_verdicts",
                "romm_get_rom_filters",
                "romm_get_rom_identifiers",
                "romm_add_rom",
                "romm_update_rom",
                "romm_update_rom_user",
                "romm_delete_roms",
                "romm_search_roms",
                "romm_search_cover",
                "romm_get_romfile",
            ),
        ),
        ProfilePurpose(
            purpose="Downloads",
            can_do="Download ROMs, ROM files and raw assets to a folder, or check their size without downloading.",
            tools=(
                "romm_download_roms",
                "romm_get_rom_content",
                "romm_head_rom_content",
                "romm_get_romfile_content",
                "romm_get_raw_asset",
                "romm_head_raw_asset",
            ),
        ),
        ProfilePurpose(
            purpose="Notes and manuals",
            can_do="Add, list, change and delete notes and manuals attached to a ROM.",
            tools=(
                "romm_*_rom_note",
                "romm_*_rom_notes",
                "romm_get_rom_note_identifiers",
                "romm_*_rom_manuals",
            ),
        ),
        ProfilePurpose(
            purpose="Platforms",
            can_do="List, create, change and delete platforms, bind folders to them and run the first-run library setup.",
            tools=(
                "romm_*_platform",
                "romm_*_platforms",
                "romm_*_platform_*",
                "romm_get_setup_library",
                "romm_create_setup_platforms",
            ),
        ),
        ProfilePurpose(
            purpose="Collections",
            can_do="List, create, change and delete collections, smart collections and virtual collections.",
            tools=(
                "romm_*_collection",
                "romm_*_collections",
                "romm_*_collection_identifiers",
                "romm_*_smart_collection*",
                "romm_*_virtual_collection*",
            ),
        ),
        ProfilePurpose(
            purpose="Saves and states",
            can_do="Upload, download, list, change, track and delete game saves and emulator save-states, and add screenshots.",
            tools=(
                "romm_*_save",
                "romm_*_saves",
                "romm_*_save_*",
                "romm_get_saves_summary",
                "romm_*_state",
                "romm_*_states",
                "romm_get_state_identifiers",
                "romm_add_screenshot",
            ),
        ),
        ProfilePurpose(
            purpose="Firmware",
            can_do="List, upload, download and delete platform firmware files.",
            tools=("romm_*_firmware", "romm_*_firmware_*"),
        ),
        ProfilePurpose(
            purpose="Devices and netplay",
            can_do="Register, list, change and delete devices and list active netplay rooms.",
            tools=("romm_*_device", "romm_*_devices", "romm_list_netplay_rooms"),
        ),
        ProfilePurpose(
            purpose="Users and sign-in",
            can_do="List, create, change and delete users, sign in and out, handle invites, password resets and OpenID, and refresh RetroAchievements.",
            tools=(
                "romm_list_users",
                "romm_get_user",
                "romm_get_user_identifiers",
                "romm_get_current_user",
                "romm_add_user",
                "romm_update_user",
                "romm_delete_user",
                "romm_login",
                "romm_login_via_openid",
                "romm_oauth_openid",
                "romm_logout",
                "romm_create_token",
                "romm_create_invite_link",
                "romm_register_user_from_invite",
                "romm_forgot_password",
                "romm_reset_password",
                "romm_refresh_retro_achievements",
            ),
        ),
        ProfilePurpose(
            purpose="Server status and tasks",
            can_do="Read statistics, configuration and health, change filesystem exclusions, and list, run and follow background tasks.",
            tools=(
                "romm_stats",
                "romm_get_config",
                "romm_heartbeat",
                "romm_metadata_heartbeat",
                "romm_add_exclusion",
                "romm_delete_exclusion",
                "romm_list_tasks",
                "romm_get_task",
                "romm_get_tasks_status",
                "romm_run_task",
                "romm_run_all_tasks",
            ),
        ),
        ProfilePurpose(
            purpose="Console download feeds",
            can_do="Produce the library feeds that homebrew installers on consoles read, and export an EmulationStation gamelist.",
            tools=("romm_*_feed", "romm_export_gamelist"),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load ROMs, platforms and collections into the knowledge graph as typed nodes.",
            tools=("rom_ingest_*",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="ROMM_URL",
            required=True,
            meaning="The address of your RomM server.",
            example="https://romm.example.com",
        ),
        ProfileSetting(
            name="ROMM_USERNAME",
            required=True,
            meaning="The RomM user the connector signs in as.",
            example="admin",
        ),
        ProfileSetting(
            name="ROMM_PASSWORD",
            required=True,
            meaning="The password of that user.",
            example="your-password",
        ),
        ProfileSetting(
            name="ROMM_TOKEN",
            required=False,
            meaning="A ready-made access token, used instead of the user name and password.",
        ),
        ProfileSetting(
            name="ROMM_AUTH_MODE",
            required=False,
            meaning="basic (the default) or oauth.",
        ),
        ProfileSetting(
            name="ROM_DIRECTORY",
            required=False,
            meaning="The folder the conversion tools work in by default.",
        ),
        ProfileSetting(
            name="ROM_ISO_TYPE",
            required=False,
            meaning="Output format of conversions; chd is the default.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Rom Manager",
    dashboard=DashboardCard(
        widget_type="rom_manager",
        name="ROM Manager",
        category="Media",
        icon="gamepad-2",
        env_prefix="ROM_MANAGER",
    ),
    profile=PROFILE,
)
