"""Writes games.json.
usage: python tools/build_catalog.py base_games.json packs_folder launcher.apk
Your packs become the newest version of each game. Versions already in the base catalog stay as older choices,
still downloaded from where they were published and still checked against their sha256."""
import copy, datetime, hashlib, json, pathlib, re, sys, zipfile
def vkey(stem_ver):  # numeric version sort: "0.9.1" -> (0,9,1), newest sorts last
    return tuple(int(n) for n in re.findall(r"\d+", stem_ver))
REPO = "ryk75/saturns-launcher"; HERE = pathlib.Path(__file__).resolve().parent.parent
base = json.load(open(sys.argv[1], encoding="utf-8")); packs = pathlib.Path(sys.argv[2]); apk = pathlib.Path(sys.argv[3])
OLD = "https://raw.githubusercontent.com/stripesvr/kernel-launcher/main/"
NOTES = {"gorilla-tag": ["Saturns Menu Port: black and white theme, search with a keyboard", "New: not tested on a headset yet. Pick the older version if it has problems"],
         "lethal-ape": ["Saturns Menu Port: black and white theme, search with a keyboard", "New: not tested on a headset yet. Pick the older version if it has problems"],
         "scary-baboon": ["Saturns Menu Port: black and white theme, search with a keyboard", "New: not tested on a headset yet. Pick the older version if it has problems"],
         "animal-company": ["Bunimod for Animal Company", "Working build, self-hosted on Saturns"],
         "gym-class": ["Saturns Menu Port (beta): Mods / Troll / Visuals / Settings, search + keyboard, Discord button", "Aimbot and fling default OFF - use private/modded lobbies. Open the menu in-game with the Start/menu button"]}
# Per-version note overrides, keyed by (id, version). Falls back to NOTES[id].
VNOTES = {("gym-class", "1.0.0"): ["Saturns Menu Port: Mods / Troll / Visuals / Settings, search + keyboard, Discord button",
                                   "Stable: aim / fling / auto-dunk locked to Gym Class after on-device recon. Aimbot/fling default OFF - private lobbies"],
          ("lethal-ape", "1.1.1"): ["Working build, self-hosted", "Fixes the crash on launch from the previous build. Reinstalls over it."],
          ("scary-baboon", "1.1.1"): ["Working build, self-hosted", "Fixes the crash on launch from the previous build. Reinstalls over it."],
          ("animal-company", "1.0.6"): ["Working build, self-hosted", "Same mods as 1.0.5, now hosted on Saturns. Reinstalls over it."]}
TEXT = {"gorilla-tag": "Saturns Menu Port, based on Seralyth", "lethal-ape": "Saturns Menu Port. Mods by Aspen, SilentErased and Stripes", "scary-baboon": "Saturns Menu Port. Mods by Stripes, Rouge and JKLModz", "animal-company": "Bunimod for Animal Company", "gym-class": "Saturns Menu Port for Gym Class (beta)"}
# Games Saturns adds that are not in the base catalog. Cover is a full URL so it is used as-is.
NEW_GAMES = [{"id": "gym-class", "name": "Gym Class", "package": "com.IRLStudios.GymClass",
              "description": "Saturns Menu Port for Gym Class (beta)", "entry": "run.sh",
              "cover": f"https://github.com/{REPO}/releases/download/gym-class-v0.9.0/gym-class-cover.webp", "versions": []}]
present = {g["id"] for g in base["games"]}
for ng in NEW_GAMES:
    if ng["id"] not in present: base["games"].append(copy.deepcopy(ng))
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest(); today = datetime.date.today().isoformat(); games = []
for g in copy.deepcopy(base["games"]):
    g["description"] = TEXT.get(g["id"], g["description"])
    if g.get("cover") and "://" not in g["cover"]: g["cover"] = OLD + g["cover"]
    g["versions"] = [v for v in g["versions"] if REPO not in v["zip"]]
    for z in sorted(packs.glob(g["id"] + "-*.zip"), key=lambda p: vkey(p.stem[len(g["id"]) + 1:])):
        ver = z.stem[len(g["id"]) + 1:]; zf = zipfile.ZipFile(z); entry = (g["versions"][0]["entry"] if g["versions"] else g.get("entry", "run.sh")); assert entry in zf.namelist(), entry
        g["versions"].insert(0, {"version": ver, "date": today, "zip": f"https://github.com/{REPO}/releases/download/{g['id']}-v{ver}/{z.name}", "size": z.stat().st_size, "sha256": sha(z), "entry": entry, "notes": VNOTES.get((g["id"], ver), NOTES[g["id"]]),
            "files": [{"name": i.filename, "size": i.file_size} for i in zf.infolist() if not i.is_dir()]})
    games.append(g)
out = {"schema": 1, "app": {"versions": [{"version": "0.3.1", "date": today, "apk": f"https://github.com/{REPO}/releases/download/launcher/SaturnsLauncher.apk", "size": apk.stat().st_size, "sha256": sha(apk), "notes": ["Launcher 0.3.1 - Gym Class added to the catalog; installs over the old build (same key)"]}]}, "removed": {}, "games": games}
(HERE / "games.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
for g in games: print(g["id"], [(v["version"], v["zip"].split("/")[3]) for v in g["versions"]])
