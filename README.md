# NetGuard AI

NetGuard AI is a local network and IoT security assessment prototype for non-expert home users. It was developed for an MSc Computer Science (Network Engineering) project at the University of Greenwich. The research asked how far AI-assisted explanations could make technical scan findings easier to understand and act on.

[Application and architecture](app/README.md) · [Tests and evaluation](tests/README.md) · [Project scripts](scripts/README.md)

## What it does

- **Light** checks discovered or selected devices using 12 TCP ports and three UDP ports. **Deep** checks one selected device using TCP ports 1–65,535 and 25 selected UDP ports.
- Nmap supplies the observations. Fixed rules decide what needs review, set its priority and provide practical first steps. Local Ollama can select reviewed plain-English wording. If the model is unavailable or its output fails validation, the report uses fixed guidance.
- Reports show coverage and unfinished checks. Users can revisit saved devices and reports, add labels or notes, and export a copy with identifiers and notes excluded by default.
- Technical terms have inline help. The interface supports keyboard access, larger text and theme preferences. Optional CVE research is requested separately and uses selected software information.

Only assess networks and devices you own or have permission to check. NetGuard restricts scan targets to the configured private IPv4 scope and asks for confirmation before starting. An open service is an observation to review. A report covers only the checks recorded in it.

## Set up on Windows

Install **Python 3.11+** with Tcl/Tk, **Nmap** and **Npcap**. For optional AI explanations, install **Ollama** and download the default model with `ollama pull llama3.2:3b`. Run these commands in PowerShell from the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock -e .
.\.venv\Scripts\python.exe -m app doctor
```

Double-click **Start NetGuard.cmd** in the project folder. To add a desktop icon, run `.\scripts\create_desktop_shortcut.ps1`. NetGuard starts in the background and opens the browser. Double-click the shortcut again to reopen it. To stop the backend, use **Close NetGuard** from its notification icon beside the clock. Closing the browser alone leaves the backend running.

For a visible diagnostic window, run `.\.venv\Scripts\python.exe -m app launch --window`. The shortcut is for everyday startup after setup.

## Run from a terminal on Linux

With Nmap and the required platform permissions in place, run:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.lock -e .
.venv/bin/python -m app doctor
.venv/bin/python -m app serve --port 8765
```

On Windows, the same `app serve` command works with `.venv\Scripts\python.exe`. Use the private session link printed by the server. NetGuard binds to loopback and saves reports under the operating system's user-data directory by default. Configuration examples are in [.env.example](.env.example). Set variables in the launch environment.

## What the evaluation found

The final report records that two readers reviewed the same saved report. Their feedback suggested that familiar device names and short guidance helped them follow selected findings. They also asked for clearer directions to device settings and a clearer distinction between findings and inconclusive checks.

The scanner comparison showed how NetGuard connects an HTTP observation to a next step. The three-model comparison showed differences in wording and response time. How much the AI wording improves understanding beyond fixed guidance remains unverified. See the [reported results and limits](tests/README.md#results-in-the-final-report).

Project references: the final MSc report, submitted 14 December 2026 (Chapters 6–9 and Appendices E–F), and the *NetGuard AI* presentation (slides 2–5).
