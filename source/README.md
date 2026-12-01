# Guide generator (source)

Builds the Shenzhen and Shanghai guides (web page + PDF) from `build.py`.

Restore working copy into /home/claude:
1. Copy every file in this folder to /home/claude/.
2. Recreate /home/claude/img/ from the published photos:
   cp -r guides/shenzhen/full/img/. /home/claude/img/ && cp -r guides/shanghai/full/img/. /home/claude/img/
3. Build: `bash make_all.sh` (Shenzhen → web/) and `bash make_sh.sh` (Shanghai → web_sh/).
4. Publish: `bash sync_gh.sh "message"` (GitHub Pages) and republish the Claude artifacts.

Claude artifacts: Shenzhen 353832f4-a5c2-44cc-ab57-b1d230790943, Shanghai a2ad057c-4e1e-4077-ab9a-a997023acd9e.
