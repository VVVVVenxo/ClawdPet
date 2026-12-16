<p align="center">
  <img src="src/anim/coding.gif" width="120" alt="coding" />
  <img src="src/anim/coffee.gif" width="120" alt="coffee" />
  <img src="src/anim/guitar.gif" width="120" alt="guitar" />
  <img src="src/anim/cheer.gif" width="120" alt="cheer" />
</p>

<h1 align="center">ClawdPet</h1>

<p align="center">
  <strong>Your Multi-Agent AI coding buddy (Claude Code · Codex · Pi), alive on a tiny screen.</strong>
</p>

<p align="center">
  <a href="https://platformio.org"><img src="https://img.shields.io/badge/PlatformIO-ESP32--S3-orange?logo=platformio" alt="PlatformIO"></a>
  <img src="https://img.shields.io/badge/MCU-ESP32--S3-blue?logo=espressif" alt="ESP32-S3">
  <img src="https://img.shields.io/badge/display-135x240-green" alt="Display">
  <img src="https://img.shields.io/badge/agents-Claude%20%7C%20Codex%20%7C%20Pi-blueviolet" alt="Agents">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-brightgreen" alt="MIT License"></a>
</p>

---

A pixel-art cyber desk pet that lives on an **M5StickS3** and reacts to your **Claude Code**, **Codex**, and **Pi Coding Agent** sessions in real time. It tracks which tool is running, counts your tool combos, levels up as you code, and responds to physical tilt and flip gestures — all 100% silent and office-friendly.

<p align="center">
  <img src="src/anim/painting.gif" width="95" alt="painting" />
  <img src="src/anim/reading.gif" width="95" alt="reading" />
  <img src="src/anim/hammer.gif" width="95" alt="hammer" />
  <img src="src/anim/gaming.gif" width="95" alt="gaming" />
  <img src="src/anim/singing.gif" width="95" alt="singing" />
  <img src="src/anim/sleeping.gif" width="95" alt="sleeping" />
</p>

---

## Features

- 🐾 **Multi-Agent Live Sync** — Tracks **Claude Code (`C`)**, **Codex (`X`)**, and **Pi (`P`)** simultaneously with brand-colored capsules
- 🎬 **21 Pixel Animations** — Day/Night smart pools (`coding`, `gaming`, `singing`, `sleeping`, `listening`, `shower`, `coffee`, `guitar`, `dragon-boat`, etc.)
- ✨ **Stage Particle Engine & Day/Night Sky** — Matrix `0/1` bits when running commands, golden `+` sparks when editing files, floating `♥` hearts when fed, plus twinkling night stars & a pixel crescent moon after 21:00
- 🎮 **RPG Level & Bug Boss Raid (`Lv.1 ~ Lv.99`)** — Every tool call from Claude/Codex/Pi deals floating damage (`-28`, `CRIT -64!`) to 8 classic Bug Bosses (`NullPtr`, `RaceCond`, `MemLeak`, `Heisenbug`, `Segfault`, `MergeDmn`, `Deadlock`, `LegacyCore`) with a live Boss HP bar on the stage floor and Page 2 RPG panel
- 🎰 **Cyber Gacha & D20 Geek Oracle** — Double-click `BtnA` to spin the Cyber Gacha (`SSR! 0-BUG`, `777 JACKPOT`, `2x ATK FEVER BUFF`), or shake the device to roll a 20-sided Programmer Decision Dice (`D20=20 NAT CRIT`, `SHIP IT!`, `LGTM`, `ADD TESTS`, `DONT PUSH!`)
- 🌠 **Shooting Star Wish & Hourly Hydrate Chime** — Catch periodic shooting stars across the sky with `BtnA` (`STAR WISH! +40XP`), plus silent top-of-the-hour hydration reminders (`XX:00 HYDRATE! ~`)
- 🔥 **Tool Combo & Live ECG Sparkline** — High-speed tool execution triggers `Nx COMBO!` badges and spikes the real-time activity heartbeat waveform in the bottom dock
- 📐 **Adaptive Gravity Tilt Physics** — Auto-calibrates to any resting desk angle in ~1s; actively tilting the device slides the pet, bubble, and particles along gravity
- 🍅 **Flip-to-Pomodoro (25m Focus Timer)** — Place the screen face-down for 1s and flip it back up to toggle a silent 25-minute Pomodoro badge (`P 25:00`)
- 📊 **4-Page Cyber HUD v4** — `Pet Stage (Oscilloscope & Cyber Pods)` → `Multi-Agent Sessions & Timeline` → `Interactive Boss Raid Arena & RPG` → `Compute Energy (Tokens & Agent Share)`
- 💾 **Persistent State** — Level, EXP, mood, streak, tasks, and sessions survive reboots via NVS flash storage

---

## How It Works

```text
Claude Code ──hook──┐
Codex CLI   ──hook──┼──► Daemon (TCP:8787) ──USB Serial──► M5StickS3 (135x240)
Pi Agent    ──ext───┘    aggregates state + tokens         renders pet + particles + HUD
```

---

## Quick Start

### 1. Flash the firmware

```bash
# List USB devices and identify the StickS3 by its SER value.
python -m serial.tools.list_ports -v
# Replace the example with the StickS3 serial number, keeping the separators.
printf '%s\n' 'AA:BB:CC:DD:EE:FF' > ~/.clawdpet_serial

# Flash the bound device with the daemon flash-lock guard.
bash tools/flash.sh
```

The daemon, direct send, serial tests and flash script use the same binding.
Without it, automatic connections stay disabled. To replace the board, update
`~/.clawdpet_serial` with its USB serial number. The daemon checks the file
on each reconnect. An explicit port must also match any configured binding.

### 2. Connect your AI Coding Agents

#### A. Claude Code (`~/.claude/settings.json`) & Codex (`~/.codex/hooks.json`)

Configure `PreToolUse`, `PostToolUse`, `UserPromptSubmit`, `Stop`, `SessionStart`, `SessionEnd` (and `Notification` for Claude Code) to invoke `tools/clawdpet_hook.py`:

```json
{
  "hooks": {
    "UserPromptSubmit": [{ "hooks": [{ "type": "command", "command": "python /path/to/ClawdPet/tools/clawdpet_hook.py" }] }],
    "PreToolUse":       [{ "hooks": [{ "type": "command", "command": "python /path/to/ClawdPet/tools/clawdpet_hook.py" }] }],
    "PostToolUse":      [{ "hooks": [{ "type": "command", "command": "python /path/to/ClawdPet/tools/clawdpet_hook.py" }] }],
    "Stop":             [{ "hooks": [{ "type": "command", "command": "python /path/to/ClawdPet/tools/clawdpet_hook.py" }] }],
    "SessionStart":     [{ "hooks": [{ "type": "command", "command": "python /path/to/ClawdPet/tools/clawdpet_hook.py" }] }],
    "SessionEnd":       [{ "hooks": [{ "type": "command", "command": "python /path/to/ClawdPet/tools/clawdpet_hook.py" }] }]
  }
}
```

#### B. Pi Coding Agent (`~/.pi/agent/extensions/clawdpet.ts`)

Copy `tools/clawdpet_pi_extension.ts` to `~/.pi/agent/extensions/clawdpet.ts`. It connects directly to `127.0.0.1:8787` over TCP with zero subprocess overhead.

---

## UI Layout (135×240 Cyber HUD)

```text
┌─────────────────────┐ y=0
│ 14:32  L5 ♥85  ⚡87% │  Top Bar: Time/Pomodoro | Level + Heart Mood | Battery + 1px EXP bar
├─────────────────────┤ y=18
│ ╭─────────────────╮ │
│ │🟣P ClawdPet >edit│ │  Top Session Pill: Agent badge (C/X/P) + Peacock bar + Project + Live Tool
│ ╰─────────────────╯ │
│   ✦        *    🌙  │  Ambient Stage: Day/Night sky + Matrix 0/1 & spark particles
│            [5x COMBO]│  Tool Combo badge
│     ╭─────────╮     │
│     │writing..│     │  Auto-width Speech Bubble (floats above pet's head, never blocks face)
│     ╰────v────╯     │
│        🐾           │  Unobstructed Pet Stage (slides with gravity tilt!)
├─────────────────────┤ y=202
│ ╭─────────────────╮ │
│ │ [C:1] [X:0] [P:1]│ │  Bottom HUD Dock Row 1: Claude (🟠) / Codex (🔵) / Pi (🟣) active capsules
│ │ OK:5  ─⋀⋁─   ●○○│ │  Bottom HUD Dock Row 2: Daily done | Live ECG Sparkline | Page dots
│ ╰─────────────────╯ │
└─────────────────────┘ y=240
```

### Physical Controls & Gestures (100% Silent)

- **BtnB click**: Cycle 4 pages (`Page 1: Pet Stage` → `Page 2: Sessions & History` → `Page 3: Boss Raid Arena & RPG` → `Page 4: Tokens & Agent Share`)
- **BtnA single-click**: Poke the pet & slash the current Bug Boss (`[A] SLASH` on Page 3, or catch a shooting star on Page 1 for `+40 EXP`!)
- **BtnA double-click**: Spin the **Cyber Gacha / Ultimate (`[2xA] GACHA`)** (`SSR! 0-BUG +40XP`, `777 JACKPOT`, `3-min 2x ATK FEVER BUFF`)
- **BtnA long-press**: Feed / Heal (`[HOLD] HEAL`, `+20~25 mood`, `+15~20 EXP`)
- **Active tilt left / right**: Pet, bubble, and particles slide along gravity (with adaptive resting baseline so angled desk stands never false-trigger)
- **Flip face-down (1s) & back up**: Toggle 25-minute Focus Pomodoro countdown (`P 25:00` badge, `+50 EXP` on completion)
- **Shake device**: Roll the **D20 Programmer Oracle (`🎲`)** (`D20=20 NAT CRIT!!`, `SHIP IT!`, `LGTM ~`, `ADD TESTS`, `DONT PUSH!`)

---

## Project Structure

```text
ClawdPet/
├── src/main.cpp                   # Firmware (21 GIFs + Particle/Physics engine + 3-Page Cyber HUD)
├── src/anim/*.gif                 # 21 embedded pixel animations
├── tools/clawdpet_daemon.py       # PC daemon (serial + TCP + 3-agent state & token aggregation)
├── tools/clawdpet_hook.py         # Claude Code & Codex hook bridge (auto-detects agent + tool)
├── tools/clawdpet_pi_extension.ts # Native TypeScript extension for Pi Coding Agent
├── tools/clawdpet_send.py         # Manual control CLI
├── tools/task_state_manager.py    # Pure-logic multi-task state machine (unit-tested)
├── tools/flash.sh                 # One-click flash script with flash-lock protection
├── platformio.ini                 # Build config
└── LEARNING.md                    # Deep-dive engineering knowledge map
```

---

## Serial Protocol

```text
idle / working / choosing / done / all_done / error      → Switch pet state
#stat T=3 W=1 D=2 C=1 X=0 P=0                            → Total/Work/Done + per-agent active counts
#sess name:state:dur:color:agent:tool|...                → Active session details (C/X/P + live tool)
#hist agent~name:ago|...                                 → Recent completed sessions history
#today D=5 S=3                                           → Daily completion count + streak days
#combo N                                                 → Tool execution combo count & ECG pulse
#tok IN=N OUT=N CACHE=N C=N X=N P=N                      → Token usage + per-agent token breakdown
#time HH:MM                                              → Clock sync
#achv NAME                                               → Trigger achievement banner
#festival name                                           → Holiday greeting (5s)
ping                                                     → pong
```

---

## License

[MIT](LICENSE) — Venox
