# Save systems

1. Store a **version number** in every save.
2. Save **text IDs**, never list positions or object references.
3. Write to a temporary file, then swap it in, keeping a **.bak** copy.
4. If loading fails, try the backup, then start clean and tell the player.
5. Clamp values after loading.
6. Upgrade old saves step by step: 1 to 2, 2 to 3.
7. Test with broken, empty and old files.

## For ZenithZeta
- M6 adds missions and saves. **Agree the ID rules first** (`NPC_01`, `SUB_xx`, quest IDs already exist).
- Save facts ("met NPC_04", "quest q012 at step 3"), not scene state, because the city is rebuilt often.
- Keep hub progress, options and story in separate blocks so a change in one cannot break the others.

## Source read
- [Unity save data versioning and migration (Uhiyama Lab)](https://uhiyama-lab.com/en/notes/unity/unity-save-data-versioning-migration/)
