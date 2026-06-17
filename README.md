# Cinnamon Panel Cloner

This directory contains a script for Linux Mint (Cinnamon) users who want to perfectly clone their primary top panel and its applets to a secondary monitor. Cinnamon does not natively support "mirrored" or "linked" panels, so this script automates the process of copying everything over.

## What this script does
When you run `clone_panel.py`, the script will:
1. Automatically back up your current Cinnamon applet layout to `~/cinnamon-applets-backup.txt` to prevent data loss.
2. Read your current Cinnamon layout and extract all applets on `panel1` (the primary monitor's top panel).
3. Generate new, unique instance IDs for a duplicate set of applets on `panel3` (the secondary monitor's top panel).
4. Automatically locate the custom configuration files for your applets (e.g. Cinnamenu, Calendar, Workspace Switcher) in `~/.config/cinnamon/spices/` and copy them over so the secondary panel behaves identically.
5. Apply the new layout directly to your desktop environment via `gsettings`.

## Usage

If you make major changes to your primary panel (like adding new applets or changing their settings) and want to re-sync those changes to your second monitor, simply run the script from the terminal:

```bash
python3 clone_panel.py
```

After the script finishes, you will need to restart the Cinnamon desktop to load the new settings into memory. You can do this quickly without logging out:
1. Press `Alt + F2`
2. Type `r`
3. Press `Enter`

Your desktop will briefly flash, and your secondary panel will be perfectly updated to match your primary panel!
