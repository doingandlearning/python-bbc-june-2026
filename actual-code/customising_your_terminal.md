# Customising Your Terminal (VS Code)

A quick guide if you want your terminal to look and behave like the one shown in the course.

There are two layers to this: how **VS Code** displays its terminal panel, and how your **shell** (fish, PowerShell, etc.) looks and behaves. You can customise either independently.

A note on shells: fish is a Mac/Linux shell and doesn't run natively on Windows. Windows users have two realistic options — use **PowerShell** (native, no extra setup) or install **WSL** to get a real fish shell. Both routes are covered below.

---

## 1. VS Code terminal settings

Open your settings as JSON: `Cmd/Ctrl + Shift + P` → **Preferences: Open User Settings (JSON)**.

**macOS / Linux (fish):**

```json
{
  "terminal.integrated.fontFamily": "MesloLGS Nerd Font",
  "terminal.integrated.fontSize": 14,
  "terminal.integrated.lineHeight": 1.2,
  "terminal.integrated.defaultProfile.osx": "fish",
  "workbench.colorCustomizations": {
    "terminal.background": "#1e1e2e",
    "terminal.foreground": "#cdd6f4"
  }
}
```

(Use `defaultProfile.linux` instead of `.osx` on Linux.)

**Windows (PowerShell):**

```json
{
  "terminal.integrated.fontFamily": "MesloLGS Nerd Font",
  "terminal.integrated.fontSize": 14,
  "terminal.integrated.lineHeight": 1.2,
  "terminal.integrated.defaultProfile.windows": "PowerShell",
  "workbench.colorCustomizations": {
    "terminal.background": "#1e1e2e",
    "terminal.foreground": "#cdd6f4"
  }
}
```

Notes:

- **Font**: use a [Nerd Font](https://www.nerdfonts.com/) (e.g. MesloLGS, FiraCode Nerd Font) if you want icons/glyphs to render correctly in the prompt. Same font setting works on all platforms.
- **Default shell**: `terminal.integrated.defaultProfile.<platform>` tells VS Code which shell to open automatically.
- **Colours**: `workbench.colorCustomizations` lets you theme just the terminal panel, separately from your editor colour theme. Keys to explore: `terminal.background`, `terminal.foreground`, `terminal.ansiBlue`, `terminal.ansiGreen`, etc.

---

## 2. Shell customisation — macOS / Linux (fish)

This is where most of the actual "look" comes from — the prompt, colours, and behaviour of the shell itself.

### Easiest option: Starship

[Starship](https://starship.rs) is a cross-shell prompt engine, configured with a single `starship.toml` file. It works the same way across fish, zsh, bash, PowerShell, etc.

```fish
# install (macOS/Linux with Homebrew)
brew install starship

# no Homebrew? use the install script instead
curl -sS https://starship.rs/install.sh | sh

# add to fish config
echo 'starship init fish | source' >> ~/.config/fish/config.fish
```

### Built-in option: fish_config

fish ships with its own theme picker — no config file editing required:

```fish
fish_config browse
```

This opens a browser tab where you can preview and select colour schemes and prompt styles live.

### Manual option: writing your own prompt

If you want full control:

- `~/.config/fish/functions/fish_prompt.fish` — defines the main prompt
- `~/.config/fish/functions/fish_right_prompt.fish` — defines a right-aligned prompt (handy for git branch, command timing, etc.)
- `fish_color_*` universal variables control syntax highlighting colours, e.g.:
  ```fish
  set -U fish_color_command blue
  set -U fish_color_error red
  ```

---

## 3. Shell customisation — Windows

### Option A: PowerShell + Starship (no WSL needed)

This gets you the same prompt look without installing a new shell, and doesn't rely on winget or scoop being available.

```powershell
# install Starship via the official install script
Invoke-RestMethod -Uri https://starship.rs/install.ps1 | Invoke-Expression
```

If that script method isn't available in your environment, download the Windows binary directly from the [Starship releases page](https://github.com/starship/starship/releases) and place it somewhere on your `PATH`.

Then add it to your PowerShell profile:

```powershell
# find (or create) your profile file
notepad $PROFILE

# add this line, save, close
Invoke-Expression (&starship init powershell)
```

Restart the terminal in VS Code and it should pick up the new prompt.

### Option B: WSL (Windows Subsystem for Linux) → real fish

If you'd rather have the exact fish setup used in the course:

1. Install WSL: open PowerShell as Administrator and run `wsl --install`
2. Restart, then open the Ubuntu app that installs to finish setup
3. Inside WSL, install fish: `sudo apt update && sudo apt install fish`
4. Install Starship inside WSL the same way as the macOS/Linux instructions above
5. In VS Code, set `"terminal.integrated.defaultProfile.windows": "WSL"` (or select the WSL profile from the terminal dropdown)

This gives Windows users an identical experience to macOS/Linux, at the cost of the extra WSL install step.

---

## Suggested starting point

If you just want something that looks good with minimal effort:

- **Mac/Linux**: install a Nerd Font, install Starship, add the init line to `config.fish`
- **Windows**: install a Nerd Font, install Starship via the script above, add the init line to your PowerShell profile

Then pick a Starship preset, e.g.:

```
starship preset nerd-font-symbols -o ~/.config/starship.toml
```

That combination covers font, icons, and prompt content without needing to touch fish's or PowerShell's own prompt functions directly.
