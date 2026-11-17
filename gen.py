#!/usr/bin/env python3
import csv
import urllib.parse as U
from pathlib import Path

ROOT = Path(__file__).resolve().parent
S = {}
for r in csv.reader((ROOT / "stats.tsv").open(), delimiter="\t"):
    stars = int(r[1]) if len(r) > 1 and r[1] != "" else None
    forks = int(r[2]) if len(r) > 2 and r[2] != "" else None
    lic = r[3] if len(r) > 3 and r[3] else "none"
    if lic.lower() in ("not specified", "unknown"):
        lic = "none"
    S[r[0]] = {
        "stars": stars,
        "forks": forks,
        "lic": lic,
        "lang": r[4] if len(r) > 4 and r[4] else "none",
        "push": r[5] if len(r) > 5 else "",
        "archived": (r[6] == "1") if len(r) > 6 else False,
    }

LICNAME = {"NOASSERTION": "Custom", "none": "None", "OTHER": "Custom"}
AS = "2026-11-17"
ACTIVE_SINCE = "2026-10-18"

RELATED_ALL = [
    ("Awesome Craft", "Awesome-Craft", "A curated list of open-source, self-hostable alternatives to popular SaaS tools."),
    ("Awesome Craft 3DPrinting", "Awesome-Craft-3DPrinting", "A curated list of open-source 3D printing tools, including slicers, firmware, printer hosts, CAD and model tools, mesh repair, printer designs, resin tools and AI print-failure detection."),
    ("Awesome Craft Agents", "Awesome-Craft-Agents", "A curated list of open-source chat apps, coding agents, self-hosted agent bots, workflow automation and image-generation UIs."),
    ("Awesome Craft AI", "Awesome-Craft-AI", "A curated list of open-source, self-hostable AI runtimes, servers, Hugging Face libraries and related infrastructure."),
    ("Awesome Craft BSC", "Awesome-Craft-BSC", "A curated list of verified open-source clients, SDKs, dev tools and protocol code for BNB Smart Chain and opBNB."),
    ("Awesome Craft Copilot", "Awesome-Craft-Copilot", "A curated list of open-source tools for Microsoft 365 Copilot, including the Agents Toolkit, declarative agents, Copilot Studio, Graph connectors, the Agents SDK, samples and prompt libraries."),
    ("Awesome Craft Creative", "Awesome-Craft-Creative", "A curated list of open-source creative apps, including the storytold Craft App Suite and tools for photo, video, animation, 3D, audio and design."),
    ("Awesome Craft CUDA", "Awesome-Craft-CUDA", "A curated list of open-source CUDA learning material, kernel libraries, tooling and portability projects."),
    ("Awesome Craft Cybersecurity", "Awesome-Craft-Cybersecurity", "A curated list of open-source cybersecurity tools, including recon and scanning, web app testing, vulnerability and secrets scanning, SIEM and detection, network monitoring and IDS, cloud and container security, forensics, threat intelligence and AI security."),
    ("Awesome Craft DeepSeek", "Awesome-Craft-DeepSeek", "A curated list of official DeepSeek repositories and open-source harnesses, serving engines, eval tools and fine-tuning stacks that work with DeepSeek models."),
    ("Awesome Craft DevOps", "Awesome-Craft-DevOps", "A curated list of open-source, self-hostable alternatives to popular DevOps and hosting SaaS tools."),
    ("Awesome Craft DNA", "Awesome-Craft-DNA", "A curated list of open-source tools for DNA, genomics and synthetic biology."),
    ("Awesome Craft Dynamics365", "Awesome-Craft-Dynamics365", "A curated list of open-source tools for Microsoft Dynamics 365, Dataverse and Power Platform, including admin toolboxes, PCF controls, CLI and ALM, SDKs, testing, starter kits and data migration."),
    ("Awesome Craft Ethereum", "Awesome-Craft-Ethereum", "A curated list of verified open-source Ethereum clients, SDKs, dev frameworks, wallets and security tools."),
    ("Awesome Craft EV", "Awesome-Craft-EV", "A curated list of open-source software and hardware for electric vehicles and charging."),
    ("Awesome Craft Gemini", "Awesome-Craft-Gemini", "A curated list of open-source tools around Google Gemini and NotebookLM, including official CLIs and SDKs, cookbooks, the Agent Development Kit, NotebookLM alternatives, podcast generators and unofficial NotebookLM tooling."),
    ("Awesome Craft GitHub", "Awesome-Craft-GitHub", "A curated list of open-source tools for GitHub and GitHub Copilot, including the gh CLI and extensions, GitHub Actions, Octokit SDKs, the GitHub MCP server, Copilot SDK and CLI, prompt collections, Copilot alternatives, Probot apps, self-hosted runners and GitHub Pages tooling."),
    ("Awesome Craft Hardware", "Awesome-Craft-Hardware", "A curated list of open-source tools for PCB, FPGA, ASIC and chip design."),
    ("Awesome Craft Hyperliquid", "Awesome-Craft-Hyperliquid", "A curated list of verified open-source SDKs, node tools, analytics and community libraries for the Hyperliquid ecosystem."),
    ("Awesome Craft Jarvis", "Awesome-Craft-Jarvis", "A curated list of open-source tools to run a personal JARVIS-style AI assistant locally, including dashboards, agent runtimes, voice, MCP connections and memory."),
    ("Awesome Craft Malaysia", "Awesome-Craft-Malaysia", "A curated list of open-source tools useful to Malaysian SMEs, with verified MyInvois support called out separately."),
    ("Awesome Craft Mars", "Awesome-Craft-Mars", "A curated list of open-source tools and open data for Mars missions and settlement planning."),
    ("Awesome Craft Neuro", "Awesome-Craft-Neuro", "A curated list of open-source tools for brain-computer interfaces, electrophysiology and neurotechnology."),
    ("Awesome Craft Robotics", "Awesome-Craft-Robotics", "A curated list of open-source robotics software and hardware, including Microduck, Unitree SDKs, open humanoids, arms, simulation and middleware."),
    ("Awesome Craft Salesforce", "Awesome-Craft-Salesforce", "A curated list of open-source tools for Salesforce development, including CLI and DX tools, Lightning Web Components, Apex frameworks, DevOps and CI, data tools, client libraries and AI integrations."),
    ("Awesome Craft SAP", "Awesome-Craft-SAP", "A curated list of open-source tools for SAP landscapes, including ABAP tooling, CAP plugins, OpenUI5 and Fiori tools, BTP SDKs, connectors, testing, CI/CD and community samples."),
    ("Awesome Craft SecondBrain", "Awesome-Craft-SecondBrain", "A curated list of open-source tools for a personal second brain, including knowledge apps, LLM memory layers, RAG over notes, capture tools, MCP servers and knowledge graphs."),
    ("Awesome Craft Solana", "Awesome-Craft-Solana", "A curated list of verified open-source Solana clients, SDKs, frameworks, explorers and program libraries."),
    ("Awesome Craft Space", "Awesome-Craft-Space", "A curated list of open-source tools for spaceflight and rockets, covering orbit simulation, telemetry, launch data and more."),
    ("Awesome Craft Starlink", "Awesome-Craft-Starlink", "A curated list of open-source tools for Starlink and other LEO satellite internet systems."),
    ("Awesome Craft Steam", "Awesome-Craft-Steam", "A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays."),
    ("Awesome Craft Web3", "Awesome-Craft-Web3", "A curated list of open-source DEX protocol code, self-custody software, indexers, frameworks and Blockchain infrastructure."),
]

TITLE = "Awesome Craft Steam"
SLUG = "Awesome-Craft-Steam"
TAGLINE = "A curated list of open-source tools around the Steam platform and PC gaming, including Proton and Wine compatibility, Steam Deck and SteamOS, library tools, Steamworks wrappers, the Steam Web API, dedicated servers, workshop modding and overlays."
SVG = "craft-steam.svg"
SVG_ALT = "Pixel-art workshop with a compatibility crate, a generic handheld on a stand and an overlay meter board on a workbench, labelled CRAFT STEAM"
LEAD = (
    "Open-source tools can now cover a large part of a Steam and Linux PC gaming workflow: "
    "Proton and other Wine-based compatibility tools, Steam Deck and SteamOS-style systems, "
    "library and artwork managers, Steamworks SDK wrappers, Steam Web API clients and bots, "
    "dedicated server tooling, workshop and mod managers, and performance overlays. The official "
    "Steam client and the official Steamworks SDK are not open source; this list covers "
    "open-source tools around that platform. Game-studio and game-development agents are listed "
    "in Awesome Craft Agents, not here. This list does not include cheats, DRM bypass tools, "
    "piracy tools or account-sharing utilities. Every GitHub entry below was checked on 2026-11-17. "
    "Check each project's licence, and Steam's subscriber agreement, before you use it. Some "
    "projects use mixed or custom licences rather than a single OSI licence, some have no licence "
    "file on GitHub, and some automation or unofficial client tools may conflict with Steam's terms; "
    "those cases are flagged in the entry text."
)
LICENCE_NOTE = (
    "Read each project licence before you use it with Steam or a Steam-related tool. Some trees, "
    "including Proton and Proton-GE, use a mix of licences rather than a single OSI identifier. "
    "Where GitHub reported no standard SPDX licence but a licence file in the tree could be read, "
    "the entry text names it. Issue trackers and some data-only repositories have no licence file."
)

C = [
    (
        "Proton, Wine and compatibility",
        None,
        [
            (
                "Bottles",
                "bottlesdevs/Bottles",
                "App for running Windows software and games on Linux, with isolated prefixes.",
            ),
            (
                "DXVK",
                "doitsujin/dxvk",
                "Vulkan-based translation layer for Direct3D 8, 9, 10 and 11, which allows running 3D applications on Linux using Wine.",
            ),
            (
                "Heroic Games Launcher",
                "Heroic-Games-Launcher/HeroicGamesLauncher",
                "Open-source game launcher for Linux, Windows and macOS that launches Epic Games Store, GOG and Amazon Games titles, often through Proton or Wine on a Steam Deck or desktop.",
            ),
            (
                "Lutris",
                "lutris/lutris",
                "Open-source desktop game manager for Linux that installs and launches games from multiple stores and sources, including through Wine and Proton.",
            ),
            (
                "Proton",
                "ValveSoftware/Proton",
                "Compatibility tool for use with the Steam client, based on Wine and additional components, which allows Windows-only games to run on Linux. The README says most users should use the Proton build shipped by the Steam client. GitHub reports no standard SPDX licence; the tree says redistribution is governed by a variety of licences and points to LICENSE.proton.",
            ),
            (
                "Proton-GE",
                "GloriousEggroll/proton-ge-custom",
                "Community Steam Play compatibility tool based on Wine and additional components, also called GE-Proton. It is a fork of official Proton and is not affiliated with Valve. GitHub reports no standard SPDX licence; the tree follows Proton's mixed-licence notice.",
            ),
            (
                "Steam Runtime",
                "ValveSoftware/steam-runtime",
                "Binary-compatible runtime environment for Steam applications on Linux, including the older LD_LIBRARY_PATH runtime and the newer Steam Linux Runtime container tools used by Proton. GitHub reports no standard SPDX licence; COPYING says the scripts contributed by Valve are MIT and that bundled packages keep their own terms.",
            ),
            (
                "umu-launcher",
                "Open-Wine-Components/umu-launcher",
                "Unified launcher for Windows games on Linux. The README describes it as a copy of the Steam Runtime Tools and Steam Linux Runtime that Valve uses for Proton, modified so it can be used outside Steam.",
            ),
            (
                "vkd3d-proton",
                "HansKristian-Work/vkd3d-proton",
                "Fork of VKD3D that holds the development branches for Proton's Direct3D 12 implementation.",
            ),
        ],
    ),
    (
        "Steam Deck and SteamOS",
        None,
        [
            (
                "Bazzite",
                "ublue-os/bazzite",
                "Custom Fedora Atomic image that brings Linux gaming to all of your devices, including handhelds, built with Universal Blue and Fedora technology.",
            ),
            (
                "ChimeraOS",
                "ChimeraOS/chimeraos",
                "Steam Big Picture based couch-gaming OS that aims to turn a PC into a console-like system. The README says this repository is not installation media and points downloads to the ChimeraOS website. This snapshot last saw a push on 2026-07-22.",
            ),
            (
                "CryoUtilities",
                "CryoByte33/steam-deck-utilities",
                "Scripts and utilities to improve performance and help manage storage on the Steam Deck, which the README also says may work on other Linux systems with limits. This snapshot last saw a push on 2024-01-31.",
            ),
            (
                "Decky Loader",
                "SteamDeckHomebrew/decky-loader",
                "Plugin loader for the Steam Deck, used to install community plugins in Game Mode.",
            ),
            (
                "EmuDeck",
                "dragoonDorise/EmuDeck",
                "Emulator configurator for the Steam Deck, which sets up emulators and Steam shortcuts for a ROM library.",
            ),
            (
                "gamescope",
                "ValveSoftware/gamescope",
                "Micro-compositor, formerly known as steamcompmgr, used as the SteamOS session compositing window manager, and also able to run nested on a regular desktop. GitHub reports no standard SPDX licence; the tree includes a BSD-2-Clause licence file.",
            ),
            (
                "Jovian-NixOS",
                "Jovian-Experiments/Jovian-NixOS",
                "Set of packages and configurations for running NixOS on the Steam Deck, also useful for a Steam Deck-like experience on other x86_64 devices.",
            ),
            (
                "NonSteamLaunchers",
                "moraroy/NonSteamLaunchers-On-Steam-Deck",
                "Script that installs UMU or GE-Proton and third-party store launchers under one Proton prefix, so those libraries can be added to Steam on a Steam Deck or Linux PC.",
            ),
        ],
    ),
    (
        "Steam clients and library tools",
        None,
        [
            (
                "Augmented Steam",
                "IsThereAnyDeal/AugmentedSteam",
                "Browser extension that adds price comparisons, status information and other extras to Steam store and community pages.",
            ),
            (
                "Ludusavi",
                "mtkennerly/ludusavi",
                "Backup tool for PC game saves, including Steam titles and other stores, with restore and preview support.",
            ),
            (
                "Millennium",
                "SteamClientHomebrew/Millennium",
                "Open-source framework for creating and managing Steam client themes and plugins. It injects into the official Steam client, which is unofficial and may break after a Steam update; check Steam's terms before you use it.",
            ),
            (
                "Playnite",
                "JosefNemec/Playnite",
                "Open-source video game library manager and launcher with support for third-party libraries such as Steam, Epic, GOG, EA App and Battle.net, plus game emulation, in one interface.",
            ),
            (
                "Protontricks",
                "Matoking/protontricks",
                "Wrapper that runs Winetricks actions for Proton-enabled Steam games, and requires Winetricks.",
            ),
            (
                "ProtonUp-Qt",
                "DavidoTek/ProtonUp-Qt",
                "Graphical tool, based on ProtonUp, for installing and managing GE-Proton and Luxtorpeda for Steam and Wine-GE for Lutris.",
            ),
            (
                "Steam for Linux",
                "ValveSoftware/steam-for-linux",
                "Official issue tracker and documentation repository for the Steam for Linux beta client. The Steam client itself is not open source, and GitHub reports no licence file.",
            ),
            (
                "Steam ROM Manager",
                "SteamGridDB/steam-rom-manager",
                "Bulk game importer and artwork manager for Steam, used to add emulators, ROMs and non-Steam shortcuts to the Steam library.",
            ),
            (
                "SteamDB Extension",
                "SteamDatabase/BrowserExtension",
                "Official SteamDB browser extension for Steam websites, adding extra store and package information.",
            ),
            (
                "SteamTinkerLaunch",
                "sonic2kk/steamtinkerlaunch",
                "Linux wrapper for the Steam client that adds custom launch options and third-party tools to a game start. This snapshot last saw a push on 2025-07-14.",
            ),
        ],
    ),
    (
        "Steamworks SDK and wrappers",
        None,
        [
            (
                "Facepunch.Steamworks",
                "Facepunch/Facepunch.Steamworks",
                "C# Steamworks implementation with Windows, Linux, macOS and Unity support, including IL2CPP, distributed as a single C# library under MIT.",
            ),
            (
                "GodotSteam",
                "GodotSteam/GodotSteam",
                "Ecosystem of tools for Godot Engine and Valve's Steam on Windows, Linux and Mac. The GitHub README says this repository has been moved to Codeberg, and the GitHub tree is archived. GitHub reports no licence file; the Codeberg tree uses the MIT licence. This snapshot last saw a GitHub push on 2025-09-22.",
            ),
            (
                "steamworks-rs",
                "Noxime/steamworks-rs",
                "Rust bindings to the Steamworks SDK.",
            ),
            (
                "Steamworks.NET",
                "rlabrecque/Steamworks.NET",
                "Steamworks wrapper for Unity and C#.",
            ),
            (
                "steamworks4j",
                "code-disaster/steamworks4j",
                "Thin Java wrapper that lets Java applications call the Steamworks C++ API. This snapshot last saw a push on 2026-05-06.",
            ),
        ],
    ),
    (
        "Steam Web API and bots",
        None,
        [
            (
                "ArchiSteamFarm",
                "JustArchiNET/ArchiSteamFarm",
                "C# application whose README states its primary purpose is farming Steam cards from multiple accounts at once, without needing the official Steam client. Check Steam's subscriber agreement before you use automation or multi-account tools.",
            ),
            (
                "node-steam-user",
                "DoctorMcKay/node-steam-user",
                "Node.js module that talks to Steam servers using the Steam client protocol, providing the functionality expected of a Steam user client. This snapshot last saw a push on 2025-12-04.",
            ),
            (
                "node-steamcommunity",
                "DoctorMcKay/node-steamcommunity",
                "Node.js module for logging into steamcommunity.com and interacting with Steam Community website interfaces.",
            ),
            (
                "steam",
                "ValvePython/steam",
                "Python package for interacting with Steam. This snapshot last saw a push on 2023-05-05.",
            ),
            (
                "steam.py",
                "Gobot1234/steam.py",
                "Async Python wrapper for the Steam API and Steam connection managers. GitHub reports no standard SPDX licence; the tree includes an MIT licence file.",
            ),
            (
                "SteamKit",
                "SteamRE/SteamKit",
                "SteamKit2 is a .NET library designed to interoperate with Valve's Steam network.",
            ),
            (
                "SteamTracking",
                "SteamTracking/SteamTracking",
                "Repository that tracks changes in Steam client and related Valve files. GitHub reports no licence file. The project previously lived at SteamDatabase/SteamTracking.",
            ),
        ],
    ),
    (
        "Dedicated server tools",
        None,
        [
            (
                "Lancache Monolithic",
                "lancachenet/monolithic",
                "Monolithic LAN cache service that can cache Steam and other CDN traffic in a single instance, used to speed up local game downloads. GitHub reports no standard SPDX licence; the tree includes an MIT licence file.",
            ),
            (
                "LinuxGSM",
                "GameServerManagers/LinuxGSM",
                "Command-line tool for deploying and managing Linux dedicated game servers, including many SteamCMD titles. GitHub reports no standard SPDX licence; the tree includes an MIT licence file.",
            ),
            (
                "Pelican",
                "pelican/panel",
                "Free, open-source game server management panel built on Laravel and Docker.",
            ),
            (
                "PHP-Source-Query",
                "xPaw/PHP-Source-Query",
                "PHP library for querying game servers that use the Source / Steam query protocol, including Steamworks games, with optional RCON for Source and Half-Life 1 servers.",
            ),
            (
                "Pterodactyl",
                "pterodactyl/panel",
                "Free, open-source game server management panel built with PHP, React and Go, which runs game servers in isolated Docker containers. GitHub reports no standard SPDX licence; the tree includes an MIT licence file and the README says the project remains MIT licensed.",
            ),
            (
                "SteamCMD Docker",
                "CM2Walki/steamcmd",
                "Minimal Docker image that contains Valve's SteamCMD binary, published on Docker Hub as cm2network/steamcmd, for installing and updating Steam dedicated servers. This snapshot last saw a push on 2026-01-25.",
            ),
        ],
    ),
    (
        "Workshop and modding",
        None,
        [
            (
                "BepInEx",
                "BepInEx/BepInEx",
                "Plugin and modding framework for Unity Mono, IL2CPP and .NET framework games, widely used with Steam titles and with managers such as r2modman.",
            ),
            (
                "DepotDownloader",
                "SteamRE/DepotDownloader",
                "Steam depot downloader that uses SteamKit2 and signs in with your own Steam account to download depots you are entitled to. It is a console tool, not a GUI, and is not a tool for redistributing games or bypassing Steam access controls.",
            ),
            (
                "MelonLoader",
                "LavaGang/MelonLoader",
                "Universal mod loader for Unity games that supports both Il2Cpp and Mono, including titles launched through Steam and Proton.",
            ),
            (
                "r2modman",
                "ebkr/r2modmanPlus",
                "Simple mod manager for several games that use the Thunderstore mod database.",
            ),
            (
                "Thunderstore",
                "Thunderstore-io/Thunderstore",
                "Source for the Thunderstore mod database and API used to download and publish game mods.",
            ),
            (
                "Vortex",
                "Nexus-Mods/Vortex",
                "Nexus Mods' open-source mod manager for installing and managing mods across supported games, including many Steam titles.",
            ),
        ],
    ),
    (
        "Stats and overlays",
        None,
        [
            (
                "GameMode",
                "FeralInteractive/gamemode",
                "Daemon and library that optimises Linux system performance on demand for games, often launched from a Steam start option. This snapshot last saw a push on 2026-06-15.",
            ),
            (
                "GOverlay",
                "benjamimgois/goverlay",
                "Qt6 graphical interface for configuring Linux gaming tools such as MangoHud, vkBasalt and Proton environment tweaks, and for generating config files and launch commands for Steam or Lutris.",
            ),
            (
                "MangoHud",
                "flightlessmango/MangoHud",
                "Vulkan and OpenGL overlay for monitoring FPS, temperatures, CPU and GPU load and other metrics.",
            ),
            (
                "vkBasalt",
                "DadSchoorse/vkBasalt",
                "Vulkan post-processing layer for Linux that can add sharpening, anti-aliasing and colour lookup tables to games. This snapshot last saw a push on 2023-05-08.",
            ),
        ],
    ),
]

INTRO = {
    "Proton, Wine and compatibility": "Official Proton and the Steam Runtime, community Proton and Wine builds, translation layers used by Steam Play, and launchers that reuse that stack outside the official Steam client.\n",
    "Steam Deck and SteamOS": "Plugin loaders, handheld utilities, SteamOS-style images and the Gamescope compositor used on Steam Deck and similar devices. Unofficial system images are not official SteamOS.\n",
    "Steam clients and library tools": "Official Steam for Linux issue tracking, library and artwork managers, Proton installers, save backup, and unofficial Steam client theming. The official Steam client itself is not open source.\n",
    "Steamworks SDK and wrappers": "Community wrappers around the official Steamworks SDK for C#, Java, Rust and Godot. The official Steamworks SDK is not open source; these projects wrap it.\n",
    "Steam Web API and bots": "Libraries for the Steam network and Steam Community web APIs, plus ArchiSteamFarm. Automation, card farming and unofficial client protocol use may conflict with Steam's subscriber agreement; check those terms before you use a bot.\n",
    "Dedicated server tools": "SteamCMD container images, Linux game-server managers, self-hosted server panels, a LAN cache for Steam downloads, and a library for the Source / Steam server query protocol.\n",
    "Workshop and modding": "Account-based Steam depot download, Nexus and Thunderstore mod managers, and common Unity mod loaders used with Steam games. Depot downloaders should only be used with accounts and packages you are entitled to.\n",
    "Stats and overlays": "Performance overlays, a GUI for configuring them, a Linux game-mode daemon, and a Vulkan post-processing layer.\n",
}

RELATED = [item for item in RELATED_ALL if item[1] != SLUG]

CATS = []
seen = set()
for n, _, _ in C:
    if n not in seen:
        CATS.append(n)
        seen.add(n)

def k(n):
    if n >= 1e6:
        return f"{n/1e6:.2f}M"
    if n >= 1000:
        return f"{n/1000:.1f}k"
    return str(n)


def anchor(n):
    return n.lower().replace(",", "").replace(" ", "-").replace(":", "")


def fact(text):
    return f'<span class="ev-fact">{text}</span>'


def estimate(text):
    return f'<span class="ev-est">{text}</span>'


def related_section():
    lines = [
        "## Related lists\n",
        "Other lists in the Awesome Craft series:\n",
    ]
    for name, repo, desc in RELATED:
        if not desc.endswith("."):
            desc += "."
        lines.append(f"- [{name}](https://github.com/EdisonTKPcom/{repo}) - {desc}")
    lines.append("")
    return "\n".join(lines) + "\n"


def item_url(repo):
    return f"https://github.com/{repo}"


def star_badge(repo):
    return f"![Stars](https://img.shields.io/github/stars/{repo}?style=flat-square&label=%E2%AD%90)"


tools = []
kind = {}
for n, _, ts in C:
    for t in ts:
        tools.append(t)
        kind[t[1]] = n

missing = [t[1] for t in tools if t[1] not in S]
if missing:
    raise SystemExit(f"missing stats for: {missing}")
repos = [t[1] for t in tools]
dupes = [repo for repo in repos if repos.count(repo) > 1]
if dupes:
    raise SystemExit(f"duplicate repos: {sorted(set(dupes))}")

# Alphabetical check within each category
for n, _, ts in C:
    names = [t[0].lower() for t in ts]
    if names != sorted(names):
        raise SystemExit(f"not alphabetical in {n}: {names}")

starred = [t for t in tools if S[t[1]]["stars"] is not None]
forked = [t for t in tools if S[t[1]]["forks"] is not None]
tot = sum(S[t[1]]["stars"] for t in starred)
forks = sum(S[t[1]]["forks"] for t in forked)
langs = sorted({S[t[1]]["lang"] for t in tools if S[t[1]]["lang"] not in ("", "none")})
dated = [t for t in tools if S[t[1]]["push"]]
active = sum(1 for t in dated if S[t[1]]["push"] >= ACTIVE_SINCE)
n_cats = len(CATS)
no_stars = [t[1] for t in tools if S[t[1]]["stars"] is None]
no_forks = [t[1] for t in tools if S[t[1]]["forks"] is None]
no_push = [t[1] for t in tools if not S[t[1]]["push"]]
archived = [t for t in tools if S[t[1]]["archived"]]

o = []
o.append(
    f"""<div align="center">

# {TITLE} [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> {TAGLINE}

<img src="assets/{SVG}" alt="{SVG_ALT}" width="100%">

![Tools](https://img.shields.io/badge/tools-{len(tools)}-6366f1?style=for-the-badge)
[![Categories](https://img.shields.io/badge/categories-{n_cats}-0ea5e9?style=for-the-badge)](#contents)
[![Combined stars](https://img.shields.io/badge/combined_stars-{k(tot)}-f59e0b?style=for-the-badge&logo=github)](#-leaderboard)
[![Stars](https://img.shields.io/github/stars/EdisonTKPcom/{SLUG}?style=for-the-badge&color=22c55e)](https://github.com/EdisonTKPcom/{SLUG}/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/EdisonTKPcom/{SLUG}?style=for-the-badge&color=ec4899)](https://github.com/EdisonTKPcom/{SLUG}/commits/main)

</div>

{LEAD}

## Contents
"""
)
o += ["- [Dashboard](#dashboard)"] + [f"- [{n}](#{anchor(n)})" for n in CATS]
o += [
    "- [Related lists](#related-lists)",
    "- [Star history](#star-history)",
]

# Dashboard
o.append(
    f"""
## Dashboard

<style>
.ev-fact{{border-bottom:3px solid #0f172a;padding-bottom:1px}}
.ev-goal{{border-bottom:3px dashed #0f172a;padding-bottom:1px}}
.ev-est{{border-bottom:3px dotted #0f172a;padding-bottom:1px}}
</style>

<table>
<tr>
<td align="center"><h2>{fact(str(len(tools)))}</h2>listed projects</td>
<td align="center"><h2>{fact(str(n_cats))}</h2>categories</td>
<td align="center"><h2>{estimate(k(tot))}</h2>combined GitHub stars</td>
<td align="center"><h2>{estimate(k(forks))}</h2>combined forks</td>
<td align="center"><h2>{estimate(f"{active}/{len(dated)}")}</h2>pushed in the last 30 days</td>
<td align="center"><h2>{fact(str(len(langs)))}</h2>languages</td>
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

- Star counts, fork counts, licences and archived flags are {fact("FACT")} values from each project's public GitHub repository page on {AS}. The unauthenticated GitHub REST API was rate-limited on the machine that built this snapshot, so those pages were used instead of `GET /repos`.
- Last-push dates are {fact("FACT")} values from each repository's commits Atom feed on {AS}. Existence of every GitHub URL was checked with `git ls-remote`.
- Primary languages are {fact("FACT")} values from the shields.io GitHub linguist language badge on {AS}. Repositories with no detectable language are omitted from the language count.
- Combined stars ({estimate(k(tot))}) and combined forks ({estimate(k(forks))}) are {estimate("ESTIMATE")}s: the arithmetic sum of those per-repository FACT counts, with no weighting and no unique-user deduplication. A person who stars two projects is counted twice. The totals cover only repositories for which that field was counted ({len(starred)} of {len(tools)} entries for stars, {len(forked)} of {len(tools)} for forks).
- Pushed in the last 30 days ({estimate(f"{active}/{len(dated)}")}) is an {estimate("ESTIMATE")}: the number of listed entries whose FACT last-push date is on or after {ACTIVE_SINCE}. The denominator is the number of entries for which a date was counted.
- Language and category counts, and the licence badges, are {estimate("ESTIMATE")}s of FACT fields. Star badges next to each entry update live and may differ from this snapshot.
"""
)

# Leaderboard
ranked = sorted(starred, key=lambda t: S[t[1]]["stars"], reverse=True)
top = ranked[:10]
max_stars = S[top[0][1]]["stars"] if top else 1

def bar(n):
    width = 20
    filled = max(1, round(n / max_stars * width)) if n else 0
    return "█" * filled

medals = {0: "🥇", 1: "🥈", 2: "🥉"}
o.append("\n### 🏆 Leaderboard\n")
o.append("Star counts in this table are FACT values from the snapshot. The bars are only a visual scale.\n")
o.append("<table>")
o.append('<tr><th>Rank</th><th>Project</th><th>Kind</th><th align="right">Stars</th><th></th></tr>')
for i, t in enumerate(top):
    rank = medals.get(i, str(i + 1))
    stars = S[t[1]]["stars"]
    o.append(
        f'<tr><td align="center">{rank}</td><td><b>{t[0]}</b></td><td>{kind[t[1]]}</td>'
        f'<td align="right">{fact(k(stars))}</td><td><code>{bar(stars)}</code></td></tr>'
    )
o.append("</table>\n")

# Stars by category
o.append("\n### Stars by category\n")
o.append("These category totals are ESTIMATE sums of the per-repository FACT star counts.\n")
o.append("```mermaid")
o.append("pie showData")
o.append("    title Combined GitHub stars by category")
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    o.append(f'    "{n}" : {sub_stars}')
o.append("```\n")

# Licences
from collections import Counter

lc = Counter(LICNAME.get(S[t[1]]["lic"], S[t[1]]["lic"]) for t in tools)
badge_bits = []
for name, count in lc.most_common():
    label = name.replace("-", "--")
    badge_bits.append(f"![{name}](https://img.shields.io/badge/{U.quote(label)}-{count}-64748b?style=flat-square)")
o.append("### Licences\n")
o.append(" ".join(badge_bits) + "\n")
o.append(
    "These badge counts are ESTIMATE tallies of the SPDX identifier GitHub returned for each repository. "
    '"Custom" or "None" means GitHub could not match a standard SPDX licence. '
    "Where a licence file in the tree could be read, the entry text names it. "
    + LICENCE_NOTE
    + "\n"
)

i = 0
while i < len(C):
    n, part, ts = C[i]
    o.append(f"## {n}\n")
    if n in INTRO:
        o.append(INTRO[n])
    while True:
        for t in ts:
            desc = t[2]
            if not desc.endswith("."):
                desc += "."
            o.append(f"- [{t[0]}]({item_url(t[1])}) - {desc} {star_badge(t[1])}")
        o.append("")
        if i + 1 < len(C) and C[i + 1][0] == n:
            i += 1
            n, part, ts = C[i]
            continue
        break
    i += 1

o.append(related_section())
o.append(
    "## Star history\n\n"
    f"[![Star History Chart](https://api.star-history.com/chart?repos=EdisonTKPcom/{SLUG}&amp;type=Date)](https://www.star-history.com/#EdisonTKPcom/{SLUG}&Date)\n"
)
o.append(
    "## Contributing\n\nContributions welcome! Read the [contribution guidelines](contributing.md) first.\n\n"
    '<div align="center">\n\n'
    "If this list helped you find a tool, give it a ⭐ so others can find it.\n\n"
    "</div>\n"
)
(ROOT / "README.md").write_text("\n".join(o))
print(
    f"wrote README.md tools={len(tools)} stars={tot} "
    f"forks={forks} langs={len(langs)} active={active}/{len(dated)} cats={n_cats}"
)
print("no_stars", no_stars, "no_forks", no_forks, "no_push", no_push)
print("archived", [t[1] for t in archived])
for n in CATS:
    sub = [t for n2, _, ts in C if n2 == n for t in ts]
    sub_stars = sum(S[t[1]]["stars"] or 0 for t in sub)
    print(f"  {n}: {len(sub)}  stars={sub_stars}")
print("languages:", ", ".join(langs))
print("licences:", lc)
