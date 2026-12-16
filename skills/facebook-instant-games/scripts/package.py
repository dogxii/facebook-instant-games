"""Pack a prepared Facebook game export. Run from the game project with Python 3.9+."""
from pathlib import Path
import argparse
import json
import sys
from zipfile import ZipFile, ZIP_DEFLATED, BadZipFile, LargeZipFile

PRIVATE = {
    "node_modules", "package.json", "package-lock.json", "credentials.json",
    "ohmygame.json", "secrets.json", "project.private.config.json",
}


def project_path(value):
    root = Path.cwd()
    p = Path(value)
    if p.is_absolute() or ".." in p.parts or not p.parts:
        raise ValueError("Use a project-relative path to a dedicated export or a new ZIP.")
    current = root
    for part in p.parts:
        current /= part
        if current.is_symlink():
            raise ValueError(f"Symlink in path: {p}")
    if current.resolve() != current or root not in current.parents:
        raise ValueError(f"Expected a path inside the project: {p}")
    return current


def entries(folder, directory):
    for path in directory.iterdir():
        name = path.name
        if name in (".DS_Store", "__MACOSX"):
            continue
        key = path.relative_to(folder).as_posix()
        if path.is_symlink() or path.resolve() != path or "\\" in name or ":" in name:
            raise ValueError(f"Unsafe export path: {key}")
        if (name.startswith(".") or name.lower() in PRIVATE
                or path.suffix.lower() in {".key", ".pem", ".p12", ".keystore", ".env"}):
            raise ValueError(f"Separate development or private files from the export: {key}")
        if path.is_dir():
            yield from entries(folder, path)
        elif not path.is_file() or (directory == folder and path.suffix.lower() == ".zip"):
            raise ValueError(f"Use a clean game export without nested builds: {key}")
        else:
            yield key, path


def content(folder):
    files = dict(entries(folder, folder))
    for key in ("index.html", "fbapp-config.json"):
        if key not in files or not files[key].stat().st_size:
            raise ValueError(f"Missing or empty file at export root: {key}")
    config = json.loads(files["fbapp-config.json"].read_text(encoding="utf-8-sig"))
    game = config.get("instant_games") if isinstance(config, dict) else None
    if not isinstance(game, dict) or game.get("navigation_menu_version") not in ("NAV_BAR", "NAV_FLOATING"):
        raise ValueError("Check instant_games.navigation_menu_version in fbapp-config.json.")
    return files


def package(source, target):
    folder, output = project_path(source), project_path(target)
    if not folder.is_dir() or output.suffix.lower() != ".zip" or output == folder or folder in output.parents:
        raise ValueError("Choose a directory and a new .zip outside it.")
    files = content(folder)
    output.parent.mkdir(parents=True, exist_ok=True)
    stream = output.open("x+b")
    try:
        with stream:
            with ZipFile(stream, "w", compression=ZIP_DEFLATED, strict_timestamps=False) as archive:
                for key, file in sorted(files.items()):
                    archive.write(file, key)
            stream.seek(0)
            with ZipFile(stream) as archive:
                if archive.namelist() != sorted(files) or archive.testzip() is not None:
                    raise BadZipFile("ZIP content verification failed.")
    except BaseException:
        output.unlink()
        raise
    print(json.dumps({"zip": str(output), "bytes": output.stat().st_size, "files": len(files)}, ensure_ascii=False))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("export")
    cli.add_argument("zip")
    args = cli.parse_args()
    try:
        package(args.export, args.zip)
    except (ValueError, OSError, BadZipFile, LargeZipFile) as err:
        sys.exit(f"Cannot package game: {err}")
