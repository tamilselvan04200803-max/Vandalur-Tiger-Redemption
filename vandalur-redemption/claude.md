# Vandalur Tiger Redemption — Project Rules

## Environment
- Blender: 5.3.1 (connected via `mcp-for-blender` on localhost:9876; keep scripts small)
- Engine: Three.js + TypeScript + Vite (Node 24)
- Physics: `@dimforge/rapier3d-compat` (`await RAPIER.init()`, fixed `1/60`s step)
- Audio: `howler` (unlock on first user click/tap)
- GLB Optimizer: `npx @gltf-transform/cli optimize <in.glb> <out.glb> --compress draco --texture-compress webp --texture-size 1024`

## Workflow Split
- Manual in Blender GUI / Tripo / Meshy / Mixamo: hero characters (T37, Paati, stray calf, kumki elephants), rigging, animations, and final shaders.
- Claude Code + Blender MCP: level greyboxing (1 unit = 1 meter), reading exact XYZ coordinates/colliders from Blender scenes, and `.glb` export/cleanup into `public/models/`.
- Always state `Blender 5.3` API compatibility in any `bpy` script; inspect scenes with `look` before exporting.

## Core Game Hooks
- Act 3 (Karanai Puducherry Paati Scene): `paati_patrol_path`, `calf_decoy`, `bush_trigger`, `cctv_pole`, `commando_redirect_target`.
- Tone: Non-violent Chennai stealth-comedy ("Puliya? Kandrukuttiya?!" CCTV false-alarm twist).