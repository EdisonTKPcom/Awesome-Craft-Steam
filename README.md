<div align="center">

# Awesome Craft Steam [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays.

<img src="assets/craft-steam.svg" alt="Pixel-art workshop with a compatibility crate, a generic handheld on a stand and an overlay meter board on a workbench, labelled CRAFT STEAM" width="100%">

![Tools](https://img.shields.io/badge/tools-55-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-8-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-279.9k-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/Awesome-Craft-Steam?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/Awesome-Craft-Steam/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/Awesome-Craft-Steam?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/Awesome-Craft-Steam/commits/main)

</div>

Open-source tools can now cover a large part of a Steam and Linux PC gaming workflow: Proton and other Wine-based compatibility tools, Steam Deck and SteamOS-style systems, library and artwork managers, Steamworks SDK wrappers, Steam Web API clients and bots, dedicated server tooling, workshop and mod managers, and performance overlays. The official Steam client and the official Steamworks SDK are not open source; this list covers open-source tools around that platform. Game-studio and game-development agents are listed in Awesome Craft Agents, not here. This list does not include cheats, DRM bypass tools, piracy tools or account-sharing utilities. Every GitHub entry below was checked on 2026-11-17. Check each project's licence, and Steam's subscriber agreement, before you use it. Some projects use mixed or custom licences rather than a single OSI licence, some have no licence file on GitHub, and some automation or unofficial client tools may conflict with Steam's terms; those cases are flagged in the entry text.

## Contents

- [Dashboard](#dashboard)
- [Proton, Wine and compatibility](#proton-wine-and-compatibility)
- [Steam Deck and SteamOS](#steam-deck-and-steamos)
- [Steam clients and library tools](#steam-clients-and-library-tools)
- [Steamworks SDK and wrappers](#steamworks-sdk-and-wrappers)
- [Steam Web API and bots](#steam-web-api-and-bots)
- [Dedicated server tools](#dedicated-server-tools)
- [Workshop and modding](#workshop-and-modding)
- [Stats and overlays](#stats-and-overlays)
- [Related lists](#related-lists)
- [Star history](#star-history)

## Dashboard

<style>
.ev-fact{border-bottom:3px solid #0f172a;padding-bottom:1px}
.ev-goal{border-bottom:3px dashed #0f172a;padding-bottom:1px}
.ev-est{border-bottom:3px dotted #0f172a;padding-bottom:1px}
</style>

<table>
<tr>
<td align="center"><h2><span class="ev-fact">55</span></h2>listed projects</td>
<td align="center"><h2><span class="ev-fact">8</span></h2>categories</td>
<td align="center"><h2><span class="ev-est">279.9k</span></h2>combined GitHub stars</td>
<td align="center"><h2><span class="ev-est">22.0k</span></h2>combined forks</td>
<td align="center"><h2><span class="ev-est">34/55</span></h2>pushed in the last 30 days</td>
<td align="center"><h2><span class="ev-fact">14</span></h2>languages</td>
</tr>
</table>

**Evidence tags**

<table>
<tr><th>Tag</th><th>Style</th><th>Meaning</th></tr>
<tr><td><span class="ev-fact">FACT</span></td><td>solid underline</td><td>A measured figure, with the source named.</td></tr>
<tr><td><span class="ev-goal">GOAL</span></td><td>dashed underline</td><td>A stated roadmap, price, ship date or plan, not a result.</td></tr>
<tr><td><span class="ev-est">ESTIMATE</span></td><td>dotted underline</td><td>A sum or count we computed from the facts.</td></tr>
</table>

This snapshot's dashboard has no GOAL figures. None of the dashboard numbers come from project roadmaps.

**Sources and method**

- Star counts, fork counts, licences and archived flags are <span class="ev-fact">FACT</span> values from each project's public GitHub repository page on 2026-11-17. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are <span class="ev-fact">FACT</span> values from each repository's commits Atom feed on 2026-11-17. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are <span class="ev-fact">FACT</span> values from the shields.io GitHub linguist language badge on 2026-11-17. Repositories with no detectable language are omitted from the language count.
- Combined stars (<span class="ev-est">279.9k</span>) and combined forks (<span class="ev-est">22.0k</span>) are <span class="ev-est">ESTIMATE</span>s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted (55 of 55 entries for stars, 55 of 55 for forks).
- Pushed in the last 30 days (<span class="ev-est">34/55</span>) is an <span class="ev-est">ESTIMATE</span>: the number of listed entries whose FACT last-push date is on or after 2026-10-18. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are <span class="ev-est">ESTIMATE</span>s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.


### 🏆 Leaderboard

Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.

<table>
<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>
<tr><td align="center">🥇</td><td><b>Proton</b></td><td>Proton, Wine and compatibility</td><td align="right"><span class="ev-fact">33.3k</span></td><td><code>████████████████████</code></td></tr>
<tr><td align="center">🥈</td><td><b>DXVK</b></td><td>Proton, Wine and compatibility</td><td align="right"><span class="ev-fact">18.5k</span></td><td><code>███████████</code></td></tr>
<tr><td align="center">🥉</td><td><b>Proton-GE</b></td><td>Proton, Wine and compatibility</td><td align="right"><span class="ev-fact">15.3k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">4</td><td><b>Playnite</b></td><td>Steam clients and library tools</td><td align="right"><span class="ev-fact">14.5k</span></td><td><code>█████████</code></td></tr>
<tr><td align="center">5</td><td><b>ArchiSteamFarm</b></td><td>Steam Web API and bots</td><td align="right"><span class="ev-fact">13.8k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">6</td><td><b>Heroic Games Launcher</b></td><td>Proton, Wine and compatibility</td><td align="right"><span class="ev-fact">12.6k</span></td><td><code>████████</code></td></tr>
<tr><td align="center">7</td><td><b>Lutris</b></td><td>Proton, Wine and compatibility</td><td align="right"><span class="ev-fact">10.4k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">8</td><td><b>Pterodactyl</b></td><td>Dedicated server tools</td><td align="right"><span class="ev-fact">9.5k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">9</td><td><b>Bazzite</b></td><td>Steam Deck and SteamOS</td><td align="right"><span class="ev-fact">9.4k</span></td><td><code>██████</code></td></tr>
<tr><td align="center">10</td><td><b>MangoHud</b></td><td>Stats and overlays</td><td align="right"><span class="ev-fact">9.2k</span></td><td><code>██████</code></td></tr>
</table>


### Stars by category

These category totals are ESTIMATE sums of the per-repository FACT star counts.

```mermaid
pie showData
    title Combined GitHub stars by category
    "Proton, Wine and compatibility" : 107653
    "Steam Deck and SteamOS" : 36670
    "Steam clients and library tools" : 43629
    "Steamworks SDK and wrappers" : 12277
    "Steam Web API and bots" : 21398
    "Dedicated server tools" : 18678
    "Workshop and modding" : 21088
    "Stats and overlays" : 18506
```

### Licences

![MIT](https://img.shields.io/badge/MIT-15-64748b?style=flat-square) ![GPL-3.0](https://img.shields.io/badge/GPL--3.0-13-64748b?style=flat-square) ![Custom](https://img.shields.io/badge/Custom-8-64748b?style=flat-square) ![LGPL-2.1](https://img.shields.io/badge/LGPL--2.1-4-64748b?style=flat-square) ![Apache-2.0](https://img.shields.io/badge/Apache--2.0-4-64748b?style=flat-square) ![None](https://img.shields.io/badge/None-3-64748b?style=flat-square) ![Zlib](https://img.shields.io/badge/Zlib-2-64748b?style=flat-square) ![GPL-2.0](https://img.shields.io/badge/GPL--2.0-2-64748b?style=flat-square) ![BSD-3-Clause](https://img.shields.io/badge/BSD--3--Clause-2-64748b?style=flat-square) ![AGPL-3.0](https://img.shields.io/badge/AGPL--3.0-2-64748b?style=flat-square)

These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "Custom" or "None" means GitHub could not match a standard SPDX licence. Where a licence file in the tree could be read, the entry text names it. Read each project licence before you use it with Steam or a Steam-related tool. Some trees, including Proton and Proton-GE, use a mix of licences rather than a single OSI identifier. Where GitHub reported no standard SPDX licence but a licence file in the tree could be read, the entry text names it. Issue trackers and some data-only repositories have no licence file.

## Proton, Wine and compatibility

Official Proton and the Steam Runtime, community Proton and Wine builds, translation layers used by Steam Play, and launchers that reuse that stack outside the official Steam client.

- [Bottles](https://github.com/bottlesdevs/Bottles) - App for running Windows software and games on Linux, with isolated prefixes. ![Stars](https://img.shields.io/github/stars/bottlesdevs/Bottles?style=flat-square&label=%E2%AD%90)
- [DXVK](https://github.com/doitsujin/dxvk) - Vulkan-based translation layer for Direct3D 8, 9, 10 and 11, which allows running 3D applications on Linux using Wine. ![Stars](https://img.shields.io/github/stars/doitsujin/dxvk?style=flat-square&label=%E2%AD%90)
- [Heroic Games Launcher](https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher) - Open-source game launcher for Linux, Windows and macOS that launches Epic Games Store, GOG and Amazon Games titles, often through Proton or Wine on a Steam Deck or desktop. ![Stars](https://img.shields.io/github/stars/Heroic-Games-Launcher/HeroicGamesLauncher?style=flat-square&label=%E2%AD%90)
- [Lutris](https://github.com/lutris/lutris) - Open-source desktop game manager for Linux that installs and launches games from multiple stores and sources, including through Wine and Proton. ![Stars](https://img.shields.io/github/stars/lutris/lutris?style=flat-square&label=%E2%AD%90)
- [Proton](https://github.com/ValveSoftware/Proton) - Compatibility tool for use with the Steam client, based on Wine and additional components, which allows Windows-only games to run on Linux. The README says most users should use the Proton build shipped by the Steam client. GitHub reports no standard SPDX licence; the tree says redistribution is governed by a variety of licences and points to LICENSE.proton. ![Stars](https://img.shields.io/github/stars/ValveSoftware/Proton?style=flat-square&label=%E2%AD%90)
- [Proton-GE](https://github.com/GloriousEggroll/proton-ge-custom) - Community Steam Play compatibility tool based on Wine and additional components, also called GE-Proton. It is a fork of official Proton and is not affiliated with Valve. GitHub reports no standard SPDX licence; the tree follows Proton's mixed-licence notice. ![Stars](https://img.shields.io/github/stars/GloriousEggroll/proton-ge-custom?style=flat-square&label=%E2%AD%90)
- [Steam Runtime](https://github.com/ValveSoftware/steam-runtime) - Binary-compatible runtime environment for Steam applications on Linux, including the older LD_LIBRARY_PATH runtime and the newer Steam Linux Runtime container tools used by Proton. GitHub reports no standard SPDX licence; COPYING says the scripts contributed by Valve are MIT and that bundled packages keep their own terms. ![Stars](https://img.shields.io/github/stars/ValveSoftware/steam-runtime?style=flat-square&label=%E2%AD%90)
- [umu-launcher](https://github.com/Open-Wine-Components/umu-launcher) - Unified launcher for Windows games on Linux. The README describes it as a copy of the Steam Runtime Tools and Steam Linux Runtime that Valve uses for Proton, modified so it can be used outside Steam. ![Stars](https://img.shields.io/github/stars/Open-Wine-Components/umu-launcher?style=flat-square&label=%E2%AD%90)
- [vkd3d-proton](https://github.com/HansKristian-Work/vkd3d-proton) - Fork of VKD3D that holds the development branches for Proton's Direct3D 12 implementation. ![Stars](https://img.shields.io/github/stars/HansKristian-Work/vkd3d-proton?style=flat-square&label=%E2%AD%90)

## Steam Deck and SteamOS

Plugin loaders, handheld utilities, SteamOS-style images and the Gamescope compositor used on Steam Deck and similar devices. Unofficial system images are not official SteamOS.

- [Bazzite](https://github.com/ublue-os/bazzite) - Custom Fedora Atomic image that brings Linux gaming to all of your devices, including handhelds, built with Universal Blue and Fedora technology. ![Stars](https://img.shields.io/github/stars/ublue-os/bazzite?style=flat-square&label=%E2%AD%90)
- [ChimeraOS](https://github.com/ChimeraOS/chimeraos) - Steam Big Picture based couch-gaming OS that aims to turn a PC into a console-like system. The README says this repository is not installation media and points downloads to the ChimeraOS website. This snapshot last saw a push on 2026-07-22. ![Stars](https://img.shields.io/github/stars/ChimeraOS/chimeraos?style=flat-square&label=%E2%AD%90)
- [CryoUtilities](https://github.com/CryoByte33/steam-deck-utilities) - Scripts and utilities to improve performance and help manage storage on the Steam Deck, which the README also says may work on other Linux systems with limits. This snapshot last saw a push on 2024-01-31. Stale: last push 2024-02-04, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/CryoByte33/steam-deck-utilities?style=flat-square&label=%E2%AD%90)
- [Decky Loader](https://github.com/SteamDeckHomebrew/decky-loader) - Plugin loader for the Steam Deck, used to install community plugins in Game Mode. ![Stars](https://img.shields.io/github/stars/SteamDeckHomebrew/decky-loader?style=flat-square&label=%E2%AD%90)
- [EmuDeck](https://github.com/dragoonDorise/EmuDeck) - Emulator configurator for the Steam Deck, which sets up emulators and Steam shortcuts for a ROM library. ![Stars](https://img.shields.io/github/stars/dragoonDorise/EmuDeck?style=flat-square&label=%E2%AD%90)
- [gamescope](https://github.com/ValveSoftware/gamescope) - Micro-compositor, formerly known as steamcompmgr, used as the SteamOS session compositing window manager, and also able to run nested on a regular desktop. GitHub reports no standard SPDX licence; the tree includes a BSD-2-Clause licence file. ![Stars](https://img.shields.io/github/stars/ValveSoftware/gamescope?style=flat-square&label=%E2%AD%90)
- [Jovian-NixOS](https://github.com/Jovian-Experiments/Jovian-NixOS) - Set of packages and configurations for running NixOS on the Steam Deck, also useful for a Steam Deck-like experience on other x86_64 devices. ![Stars](https://img.shields.io/github/stars/Jovian-Experiments/Jovian-NixOS?style=flat-square&label=%E2%AD%90)
- [NonSteamLaunchers](https://github.com/moraroy/NonSteamLaunchers-On-Steam-Deck) - Script that installs UMU or GE-Proton and third-party store launchers under one Proton prefix, so those libraries can be added to Steam on a Steam Deck or Linux PC. ![Stars](https://img.shields.io/github/stars/moraroy/NonSteamLaunchers-On-Steam-Deck?style=flat-square&label=%E2%AD%90)

## Steam clients and library tools

Official Steam for Linux issue tracking, library and artwork managers, Proton installers, save backup, and unofficial Steam client theming. The official Steam client itself is not open source.

- [Augmented Steam](https://github.com/IsThereAnyDeal/AugmentedSteam) - Browser extension that adds price comparisons, status information and other extras to Steam store and community pages. ![Stars](https://img.shields.io/github/stars/IsThereAnyDeal/AugmentedSteam?style=flat-square&label=%E2%AD%90)
- [Ludusavi](https://github.com/mtkennerly/ludusavi) - Backup tool for PC game saves, including Steam titles and other stores, with restore and preview support. ![Stars](https://img.shields.io/github/stars/mtkennerly/ludusavi?style=flat-square&label=%E2%AD%90)
- [Millennium](https://github.com/SteamClientHomebrew/Millennium) - Open-source framework for creating and managing Steam client themes and plugins. It injects into the official Steam client, which is unofficial and may break after a Steam update; check Steam's terms before you use it. ![Stars](https://img.shields.io/github/stars/SteamClientHomebrew/Millennium?style=flat-square&label=%E2%AD%90)
- [Playnite](https://github.com/JosefNemec/Playnite) - Open-source video game library manager and launcher with support for third-party libraries such as Steam, Epic, GOG, EA App and Battle.net, plus game emulation, in one interface. ![Stars](https://img.shields.io/github/stars/JosefNemec/Playnite?style=flat-square&label=%E2%AD%90)
- [Protontricks](https://github.com/Matoking/protontricks) - Wrapper that runs Winetricks actions for Proton-enabled Steam games, and requires Winetricks. ![Stars](https://img.shields.io/github/stars/Matoking/protontricks?style=flat-square&label=%E2%AD%90)
- [ProtonUp-Qt](https://github.com/DavidoTek/ProtonUp-Qt) - Graphical tool, based on ProtonUp, for installing and managing GE-Proton and Luxtorpeda for Steam and Wine-GE for Lutris. ![Stars](https://img.shields.io/github/stars/DavidoTek/ProtonUp-Qt?style=flat-square&label=%E2%AD%90)
- [Steam for Linux](https://github.com/ValveSoftware/steam-for-linux) - Official issue tracker and documentation repository for the Steam for Linux beta client. The Steam client itself is not open source, and GitHub reports no licence file. ![Stars](https://img.shields.io/github/stars/ValveSoftware/steam-for-linux?style=flat-square&label=%E2%AD%90)
- [Steam ROM Manager](https://github.com/SteamGridDB/steam-rom-manager) - Bulk game importer and artwork manager for Steam, used to add emulators, ROMs and non-Steam shortcuts to the Steam library. ![Stars](https://img.shields.io/github/stars/SteamGridDB/steam-rom-manager?style=flat-square&label=%E2%AD%90)
- [SteamDB Extension](https://github.com/SteamDatabase/BrowserExtension) - Official SteamDB browser extension for Steam websites, adding extra store and package information. ![Stars](https://img.shields.io/github/stars/SteamDatabase/BrowserExtension?style=flat-square&label=%E2%AD%90)
- [SteamTinkerLaunch](https://github.com/sonic2kk/steamtinkerlaunch) - Linux wrapper for the Steam client that adds custom launch options and third-party tools to a game start. This snapshot last saw a push on 2025-07-14. ![Stars](https://img.shields.io/github/stars/sonic2kk/steamtinkerlaunch?style=flat-square&label=%E2%AD%90)

## Steamworks SDK and wrappers

Community wrappers around the official Steamworks SDK for C#, Java, Rust and Godot. The official Steamworks SDK is not open source; these projects wrap it.

- [Facepunch.Steamworks](https://github.com/Facepunch/Facepunch.Steamworks) - C# Steamworks implementation with Windows, Linux, macOS and Unity support, including IL2CPP, distributed as a single C# library under MIT. ![Stars](https://img.shields.io/github/stars/Facepunch/Facepunch.Steamworks?style=flat-square&label=%E2%AD%90)
- [GodotSteam](https://github.com/GodotSteam/GodotSteam) - Ecosystem of tools for Godot Engine and Valve's Steam on Windows, Linux and Mac. The GitHub README says this repository has been moved to Codeberg, and the GitHub tree is archived. GitHub reports no licence file; the Codeberg tree uses the MIT licence. This snapshot last saw a GitHub push on 2025-09-22. ![Stars](https://img.shields.io/github/stars/GodotSteam/GodotSteam?style=flat-square&label=%E2%AD%90)
- [steamworks-rs](https://github.com/Noxime/steamworks-rs) - Rust bindings to the Steamworks SDK. ![Stars](https://img.shields.io/github/stars/Noxime/steamworks-rs?style=flat-square&label=%E2%AD%90)
- [Steamworks.NET](https://github.com/rlabrecque/Steamworks.NET) - Steamworks wrapper for Unity and C#. ![Stars](https://img.shields.io/github/stars/rlabrecque/Steamworks.NET?style=flat-square&label=%E2%AD%90)
- [steamworks4j](https://github.com/code-disaster/steamworks4j) - Thin Java wrapper that lets Java applications call the Steamworks C++ API. This snapshot last saw a push on 2026-05-06. ![Stars](https://img.shields.io/github/stars/code-disaster/steamworks4j?style=flat-square&label=%E2%AD%90)

## Steam Web API and bots

Libraries for the Steam network and Steam Community web APIs, plus ArchiSteamFarm. Automation, card farming and unofficial client protocol use may conflict with Steam's subscriber agreement; check those terms before you use a bot.

- [ArchiSteamFarm](https://github.com/JustArchiNET/ArchiSteamFarm) - C# application whose README states its primary purpose is farming Steam cards from multiple accounts at once, without needing the official Steam client. Check Steam's subscriber agreement before you use automation or multi-account tools. ![Stars](https://img.shields.io/github/stars/JustArchiNET/ArchiSteamFarm?style=flat-square&label=%E2%AD%90)
- [node-steam-user](https://github.com/DoctorMcKay/node-steam-user) - Node.js module that talks to Steam servers using the Steam client protocol, providing the functionality expected of a Steam user client. This snapshot last saw a push on 2025-12-04. ![Stars](https://img.shields.io/github/stars/DoctorMcKay/node-steam-user?style=flat-square&label=%E2%AD%90)
- [node-steamcommunity](https://github.com/DoctorMcKay/node-steamcommunity) - Node.js module for logging into steamcommunity.com and interacting with Steam Community website interfaces. ![Stars](https://img.shields.io/github/stars/DoctorMcKay/node-steamcommunity?style=flat-square&label=%E2%AD%90)
- [steam](https://github.com/ValvePython/steam) - Python package for interacting with Steam. This snapshot last saw a push on 2023-05-05. ![Stars](https://img.shields.io/github/stars/ValvePython/steam?style=flat-square&label=%E2%AD%90)
- [steam.py](https://github.com/Gobot1234/steam.py) - Async Python wrapper for the Steam API and Steam connection managers. GitHub reports no standard SPDX licence; the tree includes an MIT licence file. ![Stars](https://img.shields.io/github/stars/Gobot1234/steam.py?style=flat-square&label=%E2%AD%90)
- [SteamKit](https://github.com/SteamRE/SteamKit) - SteamKit2 is a .NET library designed to interoperate with Valve's Steam network. ![Stars](https://img.shields.io/github/stars/SteamRE/SteamKit?style=flat-square&label=%E2%AD%90)
- [SteamTracking](https://github.com/SteamTracking/SteamTracking) - Repository that tracks changes in Steam client and related Valve files. GitHub reports no licence file. The project previously lived at SteamDatabase/SteamTracking. ![Stars](https://img.shields.io/github/stars/SteamTracking/SteamTracking?style=flat-square&label=%E2%AD%90)

## Dedicated server tools

SteamCMD container images, Linux game-server managers, self-hosted server panels, a LAN cache for Steam downloads, and a library for the Source / Steam server query protocol.

- [Lancache Monolithic](https://github.com/lancachenet/monolithic) - Monolithic LAN cache service that can cache Steam and other CDN traffic in a single instance, used to speed up local game downloads. GitHub reports no standard SPDX licence; the tree includes an MIT licence file. ![Stars](https://img.shields.io/github/stars/lancachenet/monolithic?style=flat-square&label=%E2%AD%90)
- [LinuxGSM](https://github.com/GameServerManagers/LinuxGSM) - Command-line tool for deploying and managing Linux dedicated game servers, including many SteamCMD titles. GitHub reports no standard SPDX licence; the tree includes an MIT licence file. ![Stars](https://img.shields.io/github/stars/GameServerManagers/LinuxGSM?style=flat-square&label=%E2%AD%90)
- [Pelican](https://github.com/pelican/panel) - Free, open-source game server management panel built on Laravel and Docker. ![Stars](https://img.shields.io/github/stars/pelican/panel?style=flat-square&label=%E2%AD%90)
- [PHP-Source-Query](https://github.com/xPaw/PHP-Source-Query) - PHP library for querying game servers that use the Source / Steam query protocol, including Steamworks games, with optional RCON for Source and Half-Life 1 servers. ![Stars](https://img.shields.io/github/stars/xPaw/PHP-Source-Query?style=flat-square&label=%E2%AD%90)
- [Pterodactyl](https://github.com/pterodactyl/panel) - Free, open-source game server management panel built with PHP, React and Go, which runs game servers in isolated Docker containers. GitHub reports no standard SPDX licence; the tree includes an MIT licence file and the README says the project remains MIT licensed. ![Stars](https://img.shields.io/github/stars/pterodactyl/panel?style=flat-square&label=%E2%AD%90)
- [SteamCMD Docker](https://github.com/CM2Walki/steamcmd) - Minimal Docker image that contains Valve's SteamCMD binary, published on Docker Hub as cm2network/steamcmd, for installing and updating Steam dedicated servers. This snapshot last saw a push on 2026-01-25. ![Stars](https://img.shields.io/github/stars/CM2Walki/steamcmd?style=flat-square&label=%E2%AD%90)

## Workshop and modding

Account-based Steam depot download, Nexus and Thunderstore mod managers, and common Unity mod loaders used with Steam games. Depot downloaders should only be used with accounts and packages you are entitled to.

- [BepInEx](https://github.com/BepInEx/BepInEx) - Plugin and modding framework for Unity Mono, IL2CPP and .NET framework games, widely used with Steam titles and with managers such as r2modman. ![Stars](https://img.shields.io/github/stars/BepInEx/BepInEx?style=flat-square&label=%E2%AD%90)
- [DepotDownloader](https://github.com/SteamRE/DepotDownloader) - Steam depot downloader that uses SteamKit2 and signs in with your own Steam account to download depots you are entitled to. It is a console tool, not a GUI, and is not a tool for redistributing games or bypassing Steam access controls. ![Stars](https://img.shields.io/github/stars/SteamRE/DepotDownloader?style=flat-square&label=%E2%AD%90)
- [MelonLoader](https://github.com/LavaGang/MelonLoader) - Universal mod loader for Unity games that supports both Il2Cpp and Mono, including titles launched through Steam and Proton. ![Stars](https://img.shields.io/github/stars/LavaGang/MelonLoader?style=flat-square&label=%E2%AD%90)
- [r2modman](https://github.com/ebkr/r2modmanPlus) - Simple mod manager for several games that use the Thunderstore mod database. ![Stars](https://img.shields.io/github/stars/ebkr/r2modmanPlus?style=flat-square&label=%E2%AD%90)
- [Thunderstore](https://github.com/Thunderstore-io/Thunderstore) - Source for the Thunderstore mod database and API used to download and publish game mods. ![Stars](https://img.shields.io/github/stars/Thunderstore-io/Thunderstore?style=flat-square&label=%E2%AD%90)
- [Vortex](https://github.com/Nexus-Mods/Vortex) - Nexus Mods' open-source mod manager for installing and managing mods across supported games, including many Steam titles. ![Stars](https://img.shields.io/github/stars/Nexus-Mods/Vortex?style=flat-square&label=%E2%AD%90)

## Stats and overlays

Performance overlays, a GUI for configuring them, a Linux game-mode daemon, and a Vulkan post-processing layer.

- [GameMode](https://github.com/FeralInteractive/gamemode) - Daemon and library that optimises Linux system performance on demand for games, often launched from a Steam start option. This snapshot last saw a push on 2026-06-15. ![Stars](https://img.shields.io/github/stars/FeralInteractive/gamemode?style=flat-square&label=%E2%AD%90)
- [GOverlay](https://github.com/benjamimgois/goverlay) - Qt6 graphical interface for configuring Linux gaming tools such as MangoHud, vkBasalt and Proton environment tweaks, and for generating config files and launch commands for Steam or Lutris. ![Stars](https://img.shields.io/github/stars/benjamimgois/goverlay?style=flat-square&label=%E2%AD%90)
- [MangoHud](https://github.com/flightlessmango/MangoHud) - Vulkan and OpenGL overlay for monitoring FPS, temperatures, CPU and GPU load and other metrics. ![Stars](https://img.shields.io/github/stars/flightlessmango/MangoHud?style=flat-square&label=%E2%AD%90)
- [vkBasalt](https://github.com/DadSchoorse/vkBasalt) - Vulkan post-processing layer for Linux that can add sharpening, anti-aliasing and colour lookup tables to games. This snapshot last saw a push on 2023-05-08. Stale: last push 2023-10-04, more than 12 months before 2026-11-30. ![Stars](https://img.shields.io/github/stars/DadSchoorse/vkBasalt?style=flat-square&label=%E2%AD%90)

## Related lists

Other lists in the Awesome Craft series:

- [Awesome Craft](https://github.com/EdisonTKPcom/Awesome-Craft) - A curated list of open-source, self-hostable alternatives to popular SaaS tools.
- [Awesome Craft 3DPrinting](https://github.com/EdisonTKPcom/Awesome-Craft-3DPrinting) - A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection.
- [Awesome Craft Agents](https://github.com/EdisonTKPcom/Awesome-Craft-Agents) - A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs.
- [Awesome Craft AI](https://github.com/EdisonTKPcom/Awesome-Craft-AI) - A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure.
- [Awesome Craft AWS](https://github.com/EdisonTKPcom/Awesome-Craft-AWS) - A curated list of open-source tools for Amazon Web Services, including official SDKs and CLIs, infrastructure as code, local emulators, EKS and container tools, serverless frameworks, AI tooling, cost and FinOps utilities, security posture tools and learning material.
- [Awesome Craft Azure](https://github.com/EdisonTKPcom/Awesome-Craft-Azure) - A curated list of open-source Azure tools, including official SDKs and CLIs, Bicep and other infrastructure as code, Functions and Container Apps tooling, local emulators, AKS and cloud-native tools, Azure AI samples, cost and governance, and security posture tools.
- [Awesome Craft Bitcoin](https://github.com/EdisonTKPcom/Awesome-Craft-Bitcoin) - A curated list of open-source Bitcoin full nodes, Lightning implementations, wallets, libraries, explorers, hardware-wallet firmware and self-hosted node operating systems.
- [Awesome Craft BSC](https://github.com/EdisonTKPcom/Awesome-Craft-BSC) - A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB.
- [Awesome Craft Canva](https://github.com/EdisonTKPcom/Awesome-Craft-Canva) - A curated list of open-source tools in the Canva ecosystem, including official Apps SDK and Connect API starter kits, Canva CLI and n8n tooling, agent skills and MCP clients, community Connect API integrations, and open-source design editors, canvas libraries and programmatic graphics tools.
- [Awesome Craft ClickUp](https://github.com/EdisonTKPcom/Awesome-Craft-ClickUp) - A curated list of open-source ClickUp tools, including API clients, CLIs, MCP servers and self-hosted project-management alternatives.
- [Awesome Craft CodeGen](https://github.com/EdisonTKPcom/Awesome-Craft-CodeGen) - A curated list of open-source code-generation tools, including open code models, DeepSeek models and tooling, coding harnesses, app and UI generators, IDE assistants, review and test generators, local serving, benchmarks and prompt collections.
- [Awesome Craft Copilot](https://github.com/EdisonTKPcom/Awesome-Craft-Copilot) - A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries.
- [Awesome Craft Creative](https://github.com/EdisonTKPcom/Awesome-Craft-Creative) - A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design.
- [Awesome Craft CUDA](https://github.com/EdisonTKPcom/Awesome-Craft-CUDA) - A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects.
- [Awesome Craft Cybersecurity](https://github.com/EdisonTKPcom/Awesome-Craft-Cybersecurity) - A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security.
- [Awesome Craft Databricks](https://github.com/EdisonTKPcom/Awesome-Craft-Databricks) - A curated list of open-source tools in the Databricks ecosystem, including Apache Spark and Delta Lake, Unity Catalog, MLflow, Mosaic training libraries, official SDKs and CLIs, SQL connectors, Terraform and dbt tooling, Databricks Labs utilities, and lakehouse interop projects.
- [Awesome Craft DeepSeek](https://github.com/EdisonTKPcom/Awesome-Craft-DeepSeek) - A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models.
- [Awesome Craft DesignSystem](https://github.com/EdisonTKPcom/Awesome-Craft-DesignSystem) - A curated list of open-source design-system tools, including design editors and Figma alternatives, component libraries, company design systems, design tokens, documentation workshops, Figma API and MCP tools, AI design-to-code agents and accessibility linters.
- [Awesome Craft DevOps](https://github.com/EdisonTKPcom/Awesome-Craft-DevOps) - A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools.
- [Awesome Craft DNA](https://github.com/EdisonTKPcom/Awesome-Craft-DNA) - A curated list of open-source tools for DNA, genomics and synthetic biology.
- [Awesome Craft Dynamics365](https://github.com/EdisonTKPcom/Awesome-Craft-Dynamics365) - A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration.
- [Awesome Craft Ethereum](https://github.com/EdisonTKPcom/Awesome-Craft-Ethereum) - A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools.
- [Awesome Craft EV](https://github.com/EdisonTKPcom/Awesome-Craft-EV) - A curated list of open-source software and hardware for electric vehicles and charging.
- [Awesome Craft GCP](https://github.com/EdisonTKPcom/Awesome-Craft-GCP) - A curated list of open-source tools for Google Cloud, including official client libraries, Terraform and Pulumi providers, the Cloud Foundation Toolkit, GKE and container tools, local emulators, Functions Framework and Cloud Run samples, data and BigQuery tools, Vertex AI and MCP tooling, security and FinOps utilities and learning material.
- [Awesome Craft Gemini](https://github.com/EdisonTKPcom/Awesome-Craft-Gemini) - A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling.
- [Awesome Craft GitHub](https://github.com/EdisonTKPcom/Awesome-Craft-GitHub) - A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling.
- [Awesome Craft GTA6](https://github.com/EdisonTKPcom/Awesome-Craft-GTA6) - A curated list of open-source tools around Grand Theft Auto, centred on the GTA V and RAGE-engine ecosystem that later GTA VI PC tooling may build on, including script hooks and SDKs, FiveM and roleplay frameworks, RAGE asset tools, map and data projects, loaders and learning material.
- [Awesome Craft Hardware](https://github.com/EdisonTKPcom/Awesome-Craft-Hardware) - A curated list of open-source tools for PCB, FPGA, ASIC and chip design.
- [Awesome Craft HomeRobot](https://github.com/EdisonTKPcom/Awesome-Craft-HomeRobot) - A curated list of open-source home robots, centred on robot vacuums, including open vacuum builds, cloud-free firmware and local control for vacuums you own, Home Assistant integrations and map cards, ROS 2 home navigation, mobile manipulators and lawn-mower robots.
- [Awesome Craft Hyperliquid](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperliquid) - A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem.
- [Awesome Craft Hyperloop](https://github.com/EdisonTKPcom/Awesome-Craft-Hyperloop) - A curated list of open-source hyperloop student-pod software, control and BMS firmware, levitation and propulsion models, and related simulation tools.
- [Awesome Craft ImageGen](https://github.com/EdisonTKPcom/Awesome-Craft-ImageGen) - A curated list of open-source image generation tools, including open models, local UIs, libraries, LoRA trainers, ControlNet and editing, upscaling, ComfyUI node packs, and serving and acceleration.
- [Awesome Craft Jarvis](https://github.com/EdisonTKPcom/Awesome-Craft-Jarvis) - A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory.
- [Awesome Craft macOS](https://github.com/EdisonTKPcom/Awesome-Craft-macOS) - A curated list of open-source macOS apps and tools, including window managers, menu bar utilities, launchers, package managers, terminals, system utilities, media tools, virtualization, Swift development and privacy tools.
- [Awesome Craft Malaysia](https://github.com/EdisonTKPcom/Awesome-Craft-Malaysia) - A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately.
- [Awesome Craft Mars](https://github.com/EdisonTKPcom/Awesome-Craft-Mars) - A curated list of open-source tools and open data for Mars missions and settlement planning.
- [Awesome Craft Microsoft365](https://github.com/EdisonTKPcom/Awesome-Craft-Microsoft365) - A curated list of open-source tools for Microsoft 365, including Microsoft Graph SDKs and CLIs, PnP libraries, SharePoint Framework samples and tools, Teams and Office add-in tooling, Entra and Exchange admin and security-assessment tools, and learning resources.
- [Awesome Craft Monday](https://github.com/EdisonTKPcom/Awesome-Craft-Monday) - A curated list of open-source monday.com tools, including official SDKs and CLIs, the apps framework and examples, MCP servers, integrations, and self-hosted board and project-management alternatives.
- [Awesome Craft Neuralink](https://github.com/EdisonTKPcom/Awesome-Craft-Neuralink) - A curated list of open-source tools adjacent to intracortical brain-computer interfaces, including spike sorting, neural decoding, data standards and open recording hardware.
- [Awesome Craft Neuro](https://github.com/EdisonTKPcom/Awesome-Craft-Neuro) - A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology.
- [Awesome Craft Notion](https://github.com/EdisonTKPcom/Awesome-Craft-Notion) - A curated list of open-source Notion tools, including official SDKs, MCP servers, exporters, renderers and self-hosted wiki and workspace alternatives.
- [Awesome Craft PersonalFinance](https://github.com/EdisonTKPcom/Awesome-Craft-PersonalFinance) - A curated list of open-source personal-finance tools, including budgeting and money trackers, plain-text and double-entry bookkeeping, investment and portfolio trackers, mortgage and housing calculators, shared expenses, tax helpers and rental management.
- [Awesome Craft QuantumComputing](https://github.com/EdisonTKPcom/Awesome-Craft-QuantumComputing) - A curated list of open-source quantum computing tools, including SDKs, simulators, compilers, error-correction libraries, quantum chemistry packages and learning repositories.
- [Awesome Craft Robotics](https://github.com/EdisonTKPcom/Awesome-Craft-Robotics) - A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware.
- [Awesome Craft Salesforce](https://github.com/EdisonTKPcom/Awesome-Craft-Salesforce) - A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations.
- [Awesome Craft SAP](https://github.com/EdisonTKPcom/Awesome-Craft-SAP) - A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples.
- [Awesome Craft SecondBrain](https://github.com/EdisonTKPcom/Awesome-Craft-SecondBrain) - A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs.
- [Awesome Craft Solana](https://github.com/EdisonTKPcom/Awesome-Craft-Solana) - A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries.
- [Awesome Craft Space](https://github.com/EdisonTKPcom/Awesome-Craft-Space) - A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more.
- [Awesome Craft Spark](https://github.com/EdisonTKPcom/Awesome-Craft-Spark) - A curated list of open-source natural-language prompt-to-app builders in the spirit of the retired GitHub Spark, including local and in-browser builders, self-hosted builder platforms, artifact and UI generators, archived legacy generators, and the sandboxes and runtimes they run on.
- [Awesome Craft Starlink](https://github.com/EdisonTKPcom/Awesome-Craft-Starlink) - A curated list of open-source tools for Starlink and other LEO satellite internet systems.
- [Awesome Craft UFO](https://github.com/EdisonTKPcom/Awesome-Craft-UFO) - A curated list of open-source tools for sky observation and UAP-related data work, including all-sky cameras, meteor and fireball detection, aircraft and satellite identification, and planetarium software.
- [Awesome Craft Video](https://github.com/EdisonTKPcom/Awesome-Craft-Video) - A curated list of open-source video-making tools, including programmatic video, short-video automation, captions, FFmpeg tooling, cutting and assembly, screen recording and motion-graphics runtimes.
- [Awesome Craft VideoGen](https://github.com/EdisonTKPcom/Awesome-Craft-VideoGen) - A curated list of open-source video generation tools, including open text-to-video and image-to-video models, portrait animation, ComfyUI video workflows, video LoRA training, interpolation and upscaling, acceleration and evaluation.
- [Awesome Craft Web3](https://github.com/EdisonTKPcom/Awesome-Craft-Web3) - A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure.


## Star history

[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/Awesome-Craft-Steam&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/Awesome-Craft-Steam&Date)

## Contributing

Contributions welcome! Read the [contribution guidelines](contributing.md) first.

<div align="center">

If this list helped you find a tool, give it a ⭐ so others can find it.

</div>
