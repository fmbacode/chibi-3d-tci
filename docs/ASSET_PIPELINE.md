# Asset Pipeline

## Naming convention

Use lowercase kebab-case and stable IDs:

- `hair-spiky-blonde.glb`
- `outfit-top-orange-jacket.glb`
- `outfit-bottom-orange-pants.glb`
- `shoes-ninja-sandal.glb`
- `ninja-idle.glb`

Keep the manifest ID stable even if the display name changes. Do not reference GitHub `blob` page URLs. Use repository-relative paths such as `./assets/02_hair/hair-spiky-blonde.glb`.

## Recommended authoring/export rules

- Apply transforms before export where practical.
- Keep the character origin/pivot consistent (normally around the floor at the character's centerline).
- Use meters or one consistent scale across all parts.
- Name mesh objects clearly (`Head`, `Hair`, `Torso`, `Top`, `Bottom`, `Shoes`, etc.).
- Use glTF/GLB with PBR materials; pack textures into GLB when a single-file asset is convenient.
- For swappable parts, export each part as its own GLB or as clearly named nodes in a shared GLB.
- For animation, use a shared armature/skeleton and consistent bone names across compatible character parts.
- Keep polygon counts and texture sizes appropriate for browser rendering.

## Current model limitation

The current Mint model is a single merged mesh/material. It can be rendered and recolored by UV/region in the current customizer, but independent hair/outfit replacement and skeleton animation require a properly separated and, for animation, rigged export.
