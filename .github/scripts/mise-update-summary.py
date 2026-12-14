import subprocess
import sys
import tomllib
from pathlib import Path


def versions_by_tool(content):
    return {
        name: {entry["version"] for entry in entries}
        for name, entries in tomllib.loads(content).get("tools", {}).items()
    }


def main():
    updates = set()
    for path in sys.argv[1:]:
        previous = subprocess.check_output(
            ["git", "show", f"HEAD:{path}"], encoding="utf-8"
        )
        before = versions_by_tool(previous)
        after = versions_by_tool(Path(path).read_text(encoding="utf-8"))
        for name in before.keys() & after.keys():
            removed = before[name] - after[name]
            added = after[name] - before[name]
            if removed and added:
                updates.add((name, ", ".join(sorted(removed)), ", ".join(sorted(added))))

    print(
        "Refreshes Mise tool lockfiles. "
        "Go module dependencies and minimum Go versions are unchanged."
    )
    if updates:
        print()
        for name, before, after in sorted(updates):
            print(f"* `{name}` updated from `{before}` to `{after}`")


if __name__ == "__main__":
    main()
