#!/usr/bin/env python3
from datetime import datetime
import json
from pathlib import Path
import shutil
import sys

SETTINGS_PATH = Path.home() / ".claude" / "settings.json"
DEFAULT_VERBS_PATH = (
    Path(__file__).resolve().parent.parent / "config" / "spinnerVerbs.txt"
)


def load_verbs_from_file(filepath: Path) -> list[str]:
  """Reads verbs from a plain text file (one per line), ignoring blank lines and # comments."""
  verbs = []
  for line in filepath.read_text(encoding="utf-8").splitlines():
    cleaned = line.strip()
    if cleaned and not cleaned.startswith("#"):
      verbs.append(cleaned)
  return verbs


def backup_settings(settings_path: Path) -> Path | None:
  """Creates a timestamped backup of settings.json if it exists."""
  if not settings_path.is_file():
    return None

  timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
  backup_path = settings_path.with_name(f"{settings_path.name}.bak.{timestamp}")
  shutil.copy2(settings_path, backup_path)
  return backup_path


def main():
  import argparse

  parser = argparse.ArgumentParser(
    description="Merge spinner verbs into ~/.claude/settings.json"
  )
  parser.add_argument(
    "verbs_file", nargs="?", default=None,
    help="Path to a verbs file (default: config/spinnerVerbs.txt)"
  )
  parser.add_argument(
    "--replace", action="store_true",
    help="Replace all existing spinner verbs instead of appending"
  )
  args = parser.parse_args()

  input_path = (
      Path(args.verbs_file).expanduser()
      if args.verbs_file
      else DEFAULT_VERBS_PATH
  )

  if not input_path.is_file():
    print(f"Error: Verbs file not found -> {input_path}")
    sys.exit(1)

  new_verbs = load_verbs_from_file(input_path)

  # Load existing settings.json (or initialize if it doesn't exist)
  if SETTINGS_PATH.is_file():
    raw_settings = SETTINGS_PATH.read_text(encoding="utf-8").strip()
    settings = json.loads(raw_settings) if raw_settings else {}
  else:
    SETTINGS_PATH.parent.mkdir(parents=True, exist_ok=True)
    settings = {}

  spinner_config = settings.setdefault("spinnerVerbs", {})
  spinner_config.setdefault("mode", "append")

  if args.replace:
    old_count = len(spinner_config.get("verbs", []))
    unique_verbs = list(dict.fromkeys(new_verbs))

    if spinner_config.get("verbs") == unique_verbs:
      print("Verbs already match config. ~/.claude/settings.json was not modified.")
      return

    backup_path = backup_settings(SETTINGS_PATH)
    if backup_path:
      print(f"Backup saved to: {backup_path}")
    else:
      print("No existing settings.json found; creating a new one.")

    spinner_config["verbs"] = unique_verbs
    SETTINGS_PATH.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")

    print(
        f"Replaced {old_count} verb(s) with {len(unique_verbs)} from config."
    )
    return

  existing_verbs = spinner_config.setdefault("verbs", [])

  seen = set(existing_verbs)
  added_verbs = [v for v in new_verbs if v not in seen and not seen.add(v)]

  if not added_verbs:
    print("No new verbs to add. ~/.claude/settings.json was not modified.")
    return

  backup_path = backup_settings(SETTINGS_PATH)
  if backup_path:
    print(f"Backup saved to: {backup_path}")
  else:
    print("No existing settings.json found; creating a new one.")

  existing_verbs.extend(added_verbs)
  SETTINGS_PATH.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")

  print(
      f"Added {len(added_verbs)} new verb(s). Total verbs:"
      f" {len(existing_verbs)}."
  )


if __name__ == "__main__":
  main()

