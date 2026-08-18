# Zyre Moderation Bot

A production-ready Discord moderation, security, and community engagement bot built with **discord.py**. Features an automated moderation suite, real-time security filters, backup engines, and community leveling systems.

---

## Features

### Moderation Suite
- **Punishment Commands**: `/ban`, `/kick`, `/timeout`, `/warn`, `/slowmode`, `/purge`, and `/nick`.
- **Role Hierarchy**: Command-based role assignments and permission management.
- **Audit Trails**: Real-time logging of moderator actions and server events.

### Server Protection & Filters
- **Anti-Spam**: Auto-detects and suppresses rapid message flood attacks.
- **Anti-Invite**: Filters unauthorized Discord invite links with configurable bypass roles.
- **Anti-Swear**: Real-time text filtering with automatic warnings.
- **Join Filter**: Restricts unverified bot additions and suspicious fresh accounts.

### Community & Engagement
- **AFK System**: Global & server AFK status messages with automatic mention mentions.
- **Leveling & XP**: Activity-based leveling with customizable rank cards and leaderboard tracking.
- **Giveaways & Reminders**: Scheduled automated giveaways and personal reminder alerts.
- **Automated Backups**: Exports server roles, channels, and configuration snapshots to JSON.

---

## Installation & Setup

### Prerequisites
- Python 3.10+ or Docker & Docker Compose
- Discord Bot Token with **Message Content Intent**, **Server Members Intent**, and **Presence Intent** enabled in the [Discord Developer Portal](https://discord.com/developers/applications).

---

### Option A: Docker Compose (Recommended)

1. Clone the repository:
   ```bash
   git clone https://github.com/zyrexdz/Zyre-Moderation-Bot.git
   cd Zyre-Moderation-Bot
   ```

2. Configure environment:
   ```bash
   cp .env.example .env
   # Edit .env and enter your DISCORD_TOKEN and BOSS_ID
   ```

3. Start container:
   ```bash
   docker compose up -d
   ```

---

### Option B: Local Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/zyrexdz/Zyre-Moderation-Bot.git
   cd Zyre-Moderation-Bot
   ```

2. **Automated Setup Script**:
   - **Linux / macOS**:
     ```bash
     chmod +x setup.sh
     ./setup.sh
     ```
   - **Windows**:
     ```cmd
     setup.bat
     ```

3. **Manual Setup**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env      # On Windows: copy .env.example .env
   ```

4. **Launch the Bot**:
   ```bash
   python main.py
   ```

---

## Configuration Variables (`.env`)

| Variable | Description |
| :--- | :--- |
| `DISCORD_TOKEN` | Discord Bot authentication token |
| `BOSS_ID` | Discord User ID of the bot master / owner (bypasses permission checks) |
| `COMMAND_PREFIX` | Default prefix for legacy text commands (Default: `/`) |

---

## Discord Bot Permissions

Ensure the bot is invited with the following permissions for full functionality:
- `Administrator` (or `Manage Server`, `Manage Roles`, `Manage Channels`, `Kick Members`, `Ban Members`, `Moderate Members`)
- `Send Messages`, `Embed Links`, `Manage Messages`
- `Read Message History`
- `View Audit Log`

---

## License

Distributed under the [MIT License](LICENSE).
