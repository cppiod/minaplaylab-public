# Luban Lock guide production

## Established format

1. Match the exact puzzle name and model across the booklet and reference video. Colors are not universal part IDs.
2. Watch disassembly and assembly; record timestamps for the first opening move, inventory, insertion orientation, turns, catches and final locking action.
3. Identify every part and quantity. Keep joined frames intact; distinguish captive balls and internal catches from loose pieces.
4. Make three sections: All Parts, Assembly, Disassembly. Use numbered building-booklet pages, bilingual captions, part callouts and result views. Show the moving part's arrow on that part.
5. Add a finished assembly view checking every part and the actual locking condition. Add a finished disassembly inventory checking every loose part.
6. Explain the mechanism only when supported: e.g. Walled City's retractable catches and centrifugal action, or Hero Lock's quarter turn. Use 旋转 in Chinese and spin for Walled City's English frame action.
7. Do not invent hidden slots from a similar silhouette. When geometry is not exposed sufficiently, retain the supplied booklet joint diagrams and label their origin. Do not describe those as newly modeled or physically verified.
8. Export a printable PDF, render every page and inspect Chinese/English glyphs, captions, arrows, margins and numbering.
9. Update that puzzle's video URL in puzzles.json and mirrored puzzles.js. Register the guide in scripts/luban_pages.py; regenerate chapters and build.
10. Verify local assets, sidebar links, section anchors, PDF, sitemap and the deployed chapter. Use versioned filenames for revised images and PDFs.

## Usage constraint requested by the owner

Finish one lock at a time. After each completed lock, call the app's get_usage_limits tool before starting another. The meter reports shared account usage percentages, not exact tokens. Estimate the next guide conservatively from mechanism complexity and review work; wait if the available allowance is insufficient. Do not spend a reset credit or purchase credits automatically.

## References

- Chinese collection: https://space.bilibili.com/401367848/lists/3526579?type=season
- Chinese/English collection: https://space.bilibili.com/401367848/lists/3526569?type=season
- 24 documented designs; a claimed 25th remains unidentified.

## Completed guides before this batch

- 2401 三通 / 三根: solid schematic guide, source-specific labels.
- 2407 六根: solid schematic guide, source-specific notch pattern.
- 2415 围城: retractable-latch revision, centrifugal-force explanation, Chinese 旋转 / English spin.

## Batch order

Follow the difficulty order in scripts/luban_pages.py, skipping completed guides. Next: 2409 好汉锁, then 2402 墙角, 2421 八角球, 2398 足球锁, 2404 鲁班球, 2406 六片拼, 2413 心心相印, 2412 兄弟同心, 2400 小九通, 2403 梅花锁, 2419 方锁, 2411 圆球, 2418 酒桶, 2414 爱心锁, 2408 孔明球, 2405 笼中取球, 2417 笼中取宝, 2399 中字锁, 2416 十五通, 2410 准心, 2420 二十四锁.
