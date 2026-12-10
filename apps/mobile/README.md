# apps/mobile — LABIMPITO app (React Native, client)

Not created yet. The UI is being prototyped in Figma first.

When the design is ready, scaffold the Expo app in this folder. The app will:

- capture or upload an image of Baybayin text,
- send it to the server in `services/api` (`POST /recognize`),
- show the detected glyphs, B17 vs B17+, the top 3 Filipino readings and the English translation,
- offer Filipino → Baybayin and Filipino → English text translation.

It uses the shared label map from `packages/shared` (`@labimpito/shared`).
