"""Package tracked skill sources and exercise the actual ZIP contents."""
import json
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

out = Path("dist")
out.mkdir(exist_ok=True)
skills = sorted(p for p in Path("skills").iterdir() if p.is_dir())
if not skills:
    raise ValueError("No skills")
for folder in skills:
    name = folder.name
    version = (folder / "VERSION").read_text().strip()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        raise ValueError((name, version))
    source = (folder / "SKILL.md").read_text()
    meta = source.split("---", 2)[1]
    if len(name)>64 or f"name: {name}" not in meta.splitlines() or not re.search(r"^description: .{1,1024}$",meta,re.M):
        raise ValueError("Check skill frontmatter")
    target = out / (name+".zip")
    files = subprocess.check_output(["git","ls-files","-z","--",str(folder)]).decode().split("\0")
    with zipfile.ZipFile(target,"w",zipfile.ZIP_DEFLATED) as archive:
        for f in sorted(filter(None,files)):
            path = Path(f)
            if path.is_symlink():
                raise ValueError(f)
            if path != folder / "VERSION":
                archive.write(path,path.relative_to("skills"))
    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(target) as archive:
        if archive.testzip():
            raise ValueError("ZIP integrity failure")
        archive.extractall(tmp)
        root = Path(tmp)/name
        for link in re.findall(r"\]\(([^)]+)\)",source):
            if not link.startswith("https://") and not (root/link).is_file():
                raise ValueError(link)
        if not list((root/"tests").glob("test*.py")):
            raise ValueError("Missing tests")
        subprocess.run([sys.executable,"-B","-m","unittest","discover","-s","tests"],cwd=root,check=True)
    print(name, version, target)

# Reuse the exact tested standalone files. Healthy Artifacts owns the version.

skill = "healthy-artifacts"
version = (Path("skills") / skill / "VERSION").read_text().strip()
assets = Path("plugin")
manifest_path = ".claude-plugin/plugin.json"
manifest = json.loads((assets / manifest_path).read_text())
manifest["version"] = version
if (manifest["name"], manifest["displayName"], manifest["icon"]) != (
    "food-for-thought", "Food for Thought", "./logo.png"
):
    raise ValueError("Unexpected plugin metadata")
plugin_zip = out / "food-for-thought.zip"
with zipfile.ZipFile(out / (skill + ".zip")) as standalone:
    with zipfile.ZipFile(plugin_zip, "w", zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr(manifest_path, json.dumps(manifest, indent=2) + "\n")
        for name in ("README.md", "logo.png"):
            bundle.write(assets / name, name)
        for name in standalone.namelist():
            bundle.writestr("skills/" + name, standalone.read(name))

    with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(plugin_zip) as bundle:
        if bundle.testzip() or json.loads(bundle.read(manifest_path)) != manifest:
            raise ValueError("Invalid plugin archive")
        if not bundle.read(manifest["icon"][2:]).startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("Invalid plugin icon")
        for name in standalone.namelist():
            if bundle.read("skills/" + name) != standalone.read(name):
                raise ValueError("Skill mismatch: " + name)
        bundle.extractall(tmp)
        subprocess.run([sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests"],
                       cwd=Path(tmp) / "skills" / skill, check=True)
print(manifest["displayName"], version, plugin_zip)
