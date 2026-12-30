# Penpot - self-host attempt, what works, how to open the files

Penpot is a free, open-source (MPL-2.0) design tool, a Figma alternative that can be self-hosted. Tried 2026-12-30 in this cloud session. Outcome: **worked**. Penpot 2.18.7 ran locally, our three sample designs went in as editable vector layers, and an exported `.penpot` file is in the repo.

## What was done

| Step | Result |
|---|---|
| Compose file from the official repo (`penpot/penpot`, `docker/images/docker-compose.yaml`) | ok |
| Pull official images `penpotapp/frontend`, `backend`, `exporter`, `admin-console`, `mcp` 2.18, `postgres:15`, `valkey/valkey:8.1`, `axllent/mailpit` | ok, about 35 s |
| First start | frontend crash-looped: nginx could not bind IPv6 (`[::]:8080 ... Address family not supported`). Fixed with `PENPOT_DISABLE_IPV6_LISTEN: "true"`, which the compose file already offers. |
| Our changes to the compose file | port bound to `127.0.0.1` only, random secret key, telemetry off, flags `enable-registration enable-login-with-password enable-access-tokens disable-telemetry` added |
| Local account on that local instance only | `designer@towering.local`, created with the backend's `manage.py create-profile`; password stored outside Git in `/home/user/thirdparty/penpot/local-account.txt` |
| Must use `http://localhost:9001`, not `127.0.0.1` | the frontend calls the API at its public URI; another host name fails on CORS |
| Import designs | scripted: `design/_penpot/penpot-import.mjs` logs in through the RPC API, creates a file, opens the workspace in headless Chromium and feeds each SVG to Penpot's own image-import input (same as Shift+K). Penpot turns the SVG into groups and paths (about 1,570 shapes for the three). One page per design, each wrapped in a board at 0,0. |
| Export | RPC `export-binfile` (answers as a server-sent-event stream; the `end` event holds the download URI) to `design/_penpot/towering-ad-templates.penpot` (2.3 MB, Penpot v3 zip format) |
| Check | the exported file was imported back into Penpot with `import-binfile` without errors |

Repeat from scratch in a fresh session (run from the workspace root):

```bash
bash design/_penpot/setup-penpot.sh         # pulls, starts, creates the local account
bash design/_render/setup.sh                # the import script uses the renderer's Playwright
node design/_render/render.mjs --batch design/_render/templates --out design/_render/samples --svg
node design/_penpot/penpot-import.mjs --name "Towering ad templates (samples)" \
  --out design/_penpot/towering-ad-templates.penpot \
  design/_render/samples/story-9x16.svg design/_render/samples/feed-4x5.svg design/_render/samples/tip-1x1.svg
```

The same command takes any day's SVGs (`render.mjs ... --svg` writes them).

## Known limits

1. **Scale.** Penpot 2.18 does not import SVG at 1:1. Our boards came in at the story 972x1728 and square 972x972 (0.9x) and the feed card 810x1013 (0.75x). Scripted resizing with Penpot's scale-content mode did not take, so each board keeps its imported size with the content intact. To fix in Penpot: select the board, turn on proportional scaling of content (key K, "scale text/content"), lock the ratio and set W to 1080. Or simply export from Penpot at 1.111x (story, square) or 1.333x (feed).
2. **Text is outlined.** The SVG path goes through Chrome's PDF, so Arabic text arrives as vector shapes, not editable text layers. Shaping is perfect, but to change a word you edit the HTML/JSON and re-render. Live Arabic text in Penpot would mean retyping it there.
3. **Logo images missing.** The PNG logos embedded in the SVG did not show in Penpot's import. Place `design/brand/*.png` on the board by hand (drag in) if the Penpot file is used as a master.
4. The local server lives only in this cloud session and stops with it. Nothing was published or shared, and no hosted Penpot account was made.

## How the owner opens the file

Either way, nothing needs installing except a browser:

- **Penpot in the cloud (design.penpot.app):** sign in or create a free account (the owner's choice; we did not), Drafts > Import > choose `towering-ad-templates.penpot`.
- **A self-hosted Penpot of the owner's:** same Import menu. The repo's `setup-penpot.sh` shows the compose changes that worked.

The PNGs in `design/_render/samples/` and each `design/day-NN/` folder stay the delivery files. Penpot is optional, for hand edits.

## Not used, noted

The compose file also runs `penpotapp/mcp`, Penpot's MCP server that lets an AI agent drive the Penpot editor through a plugin open in the browser. It could make live editing scriptable, but wiring it to this team means adding a connector, which is the owner's call. Not attempted.
