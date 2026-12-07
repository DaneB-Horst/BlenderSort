# BlenderSort — Automatic Scene Organizer

A lightweight Blender add-on that automatically organizes scene objects into categorized collections based on object type, name keywords, and modifiers.

## Features

- **Automatic classification** — Sorts objects into collections like Cameras, Lights, Models, FX, Animation, Environment, Render, and Utilities.
- **Color-coded collections** — Assigns colored tags to each collection for quick visual identification.
- **Smart detection** — Uses a combination of object type, naming keywords, and modifier analysis to classify objects accurately.
- **Cleanup mode** — Optionally removes empty collections left behind after reorganization.
- **Preview mode** — Preview the organization before applying it to avoid unwanted changes.
- **Compatible with Blender 4.x / 5.x**

## Installation

1. Download `BlenderSort.py`
2. In Blender, go to **Edit > Preferences > Add-ons**
3. Click **Install…** and select the file
4. Enable the add-on by checking the box next to it

## Usage

1. Open your scene in Blender
2. Run the add-on from the toolbar or search for it in the sidebar
3. The scene will be organized automatically

## Settings

| Setting | Default | Description |
|---|---|---|
| `PREVIEW_ONLY` | `False` | Set to `True` to preview changes without applying them |
| `MOVE_OBJECTS` | `True` | Remove objects from previous collections and place them exclusively in assigned ones |
| `SET_COLLECTION_COLOURS` | `True` | Apply color tags to the organized collections |
| `CLEAN_EMPTY_COLLECTIONS` | `True` | Remove empty collections after organization |

## Collection Categories

| Collection | Purpose |
|---|---|
| **CAMERAS** | All camera objects |
| **LIGHTS** | All light objects |
| **MODELS** | Default category for meshes and unclassified objects |
| **ANIMATION** | Armatures, rigs, controllers, and animation-related empties |
| **FX** | Particle systems, simulations, force fields, and effect objects |
| **ENVIRONMENT** | Terrain, landscape, sky, buildings, vegetation, and scenery |
| **RENDER** | Render helpers, targets, and setup objects |
| **UTILITIES** | Empties, locators, helpers, proxies, and guide objects |

## Classification Logic

Objects are classified using this priority order:

1. **Cameras** — Any object of type `CAMERA`
2. **Lights** — Any object of type `LIGHT`
3. **FX** — Objects with FX modifiers (Fluid, Particle, Explode, Cloth), force fields, or matching FX keywords
4. **Animation** — Armatures, empties with animation data, or objects matching animation keywords
5. **Environment** — Objects matching environment-related keywords
6. **Render** — Objects matching render-related keywords
7. **Utilities** — Empties, speakers, light probes, or objects matching utility keywords
8. **Models** — Everything else (default fallback)

## Customization

You can customize classification by editing the keyword lists at the top of the script:

- `ENVIRONMENT_KEYWORDS`
- `FX_KEYWORDS`
- `ANIMATION_KEYWORDS`
- `RENDER_KEYWORDS`
- `UTILITY_KEYWORDS`

You can also modify the collection names, color tags, and classification order directly in the `COLLECTIONS` dictionary.

## Known Limitations

- Objects already in a collection may still appear in multiple collections if they are linked.
- Custom object types not covered by the classification rules will default to **MODELS**.
- Preview mode shows what *would* happen but does not move objects.

## License

[Add your license here — e.g., MIT, GPL, etc.]

## Feedback

Found a bug or have a suggestion? Open an issue on GitHub or submit a pull request.
