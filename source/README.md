# Guide generator (source)

> **Always start from this repo, never from a local copy left over in an old chat.**
> Several chats edit these guides. Before any change: `git pull` (or fresh clone), copy `source/*` over the working copy, rebuild, then publish. If a push is rejected or an artifact publish reports a version conflict, someone else changed it: re-pull and re-apply your edit on top; never force-push or republish an older build.
> Change log: 2026-12-26: Shanghai hairy crab card added (Theo doesn't want to name a place himself; links out). 2026-12-26: added Theo's own photos of Ren He Guan (rhg_pork, rhg_crab) and three-shrimp noodles (sanxia); rhg_crab and sanxia are upscaled previews, swap in full-size ones when Theo sends them. 2026-12-26: Shanghai squirrel fish: "no specific place" clarified as Shanghai only. Shanghai Ren He Guan rewritten with links + eel photo; Xinjiang bullets + zhuafan photo, Shanghai only. 2026-12-06: Shenzhen OH Bay "Michelin-starred" -> "Michelin-recommended" (5 spots).

Builds the Shenzhen and Shanghai guides (web page + PDF) from `build.py`.

Restore working copy into /home/claude:
1. Copy every file in this folder to /home/claude/.
2. Recreate /home/claude/img/ from the published photos:
   cp -r guides/shenzhen/full/img/. /home/claude/img/ && cp -r guides/shanghai/full/img/. /home/claude/img/
3. Build: `bash make_all.sh` (Shenzhen → web/) and `bash make_sh.sh` (Shanghai → web_sh/).
4. Publish: `bash sync_gh.sh "message"` (GitHub Pages) and republish the Claude artifacts.

Claude artifacts: Shenzhen 353832f4-a5c2-44cc-ab57-b1d230790943, Shanghai a2ad057c-4e1e-4077-ab9a-a997023acd9e.

fei-da-chu/ is a standalone page (no generator). Public copy of the Claude artifact dcf92ee8-8f11-4925-b3e2-b9ec909784ca: re-apply recipe changes here by hand.
