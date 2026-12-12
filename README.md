# Vandalur Tiger Redemption

A non-violent Chennai stealth-comedy 3D web game (*"Puliya? Kandrukuttiya?!"* — CCTV false-alarm twist), built with **Three.js**, **TypeScript**, **Rapier3D**, **Howler.js**, and **Vite**, alongside **Blender 5.3** scene & texture pipelines.

## Tech Stack

- **Engine:** [Three.js](https://threejs.org/) + TypeScript + [Vite](https://vite.dev/)
- **Physics:** `@dimforge/rapier3d-compat` (fixed `1/60`s step)
- **Audio:** [Howler.js](https://howlerjs.com/)
- **3D Pipeline:** Blender 5.3 (`blender/scenes`, `blender/scripts`, `textures/`)

## Project Structure

```text
.
├── vandalur-redemption/   # Main Vite + TypeScript game app
│   ├── src/               # Core game loop, entities, levels, UI
│   ├── public/            # Static assets, audio, and optimized .glb models
│   ├── blender/           # Blender scenes and automation scripts
│   └── package.json
└── textures/              # Tiger 3D model textures & texture-fix scripts
```

## Getting Started

```bash
cd vandalur-redemption
npm install
npm run dev
```

### Build for Production

```bash
cd vandalur-redemption
npm run build
npm run preview
```
