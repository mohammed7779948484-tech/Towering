# films/ - finished advertising films, one folder each

Each folder is a self-contained, renderable project. It reads company facts from `company/` and never redefines them. The offer inside a film is the campaign's own offer, given by the owner for that film.

| Film | What it is | Start at |
|---|---|---|
| `on-this-day/` | «في مثل هذا اليوم», 43 s vertical ad for the 249 SAR visit, V2.2 | [on-this-day/README.md](on-this-day/README.md) |

## Inside `on-this-day/`

| Path | Holds |
|---|---|
| `delivery/` | preview video (540x960), storyboard, and the archived «الدفع بعد الشغل» version |
| `RENDER.bat` | one double-click on Windows: prepares the tools, then renders the full 1080x1920 film |
| `docs/` | Arabic ad caption, notes, treatment |
| `archive/` | small zips that switch the project between the two versions |
| `comp/ audio/ blender/ assets/ config/ pipeline/ tools/` | the source |

## Rules

- Pictures and the switch zips are allowed in Git here, by the owner's request, because the film does not render without them. The original company bundle still stays out.
- Rendered frames, downloaded tools and final outputs stay out of Git (`on-this-day/.gitignore`).
- The full-quality video is rendered on the owner's PC. What is stored here is the reviewed preview.
