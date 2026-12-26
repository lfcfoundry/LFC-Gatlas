# Changelog

- 2026.12.25.2205: census blocks stay on screen in quick drags. Some longest pauses grew, for example Styles zoom 0.24 to 0.37 s in Chromium and Places across states 0.07 to 0.13 s in Firefox.
- 2026.12.25.2017: smoother zooms. Safari-type browsers move about 6% slower from city to suburbs, and the longest Places zoom pause grew a little (up to about 0.23 s).
- 2026.12.25.1929: a small "Finest: Census blocks" note under the zoom buttons names the finest level the page holds.
- 2026.12.25.1913: calmer zooms and steadier names, a fade between levels, five layers you can blend, and new looks Oslo, Spotlight, Ridgelines and Atlas border 1.1.0. The Styles zoom is 11 to 22% slower. The hexbin move from city to suburbs is 7% slower in WebKitGTK.
- 2026.12.25.1707: typed sizes are faster, the phone panel is shorter, Wall Street Gray is new, and Biggest movers is taller.
- 2026.12.25.1629: you can set the hexbin sizes. Worst hexbin zoom pause is a bit longer (up to about 0.3 s), and the phone panel covers more until you tap Hide.
- 2026.12.25.1353: five new looks ("Atlas" is now "Atlas border") and an Animate button that saves GIFs and videos. Street map zooms Hexbins more slowly than Atlas border; Hexbins no longer show hills in gaps, Canada or Mexico.
- 2026.12.25.1332: new "Your data" panel: paste your own table and color the map with it. It stays on your device.
- 2026.12.25.1253: census blocks appear close up (loaded online) and zooms are gentler. About 7% slower in two moves in Firefox, a brief blank patch in one, and one half-second pause in WebKitGTK.
- 2026.12.25.0838: highway switches and two new looks, City lights and Landscape; pale Hexbins in very quick zooms fixed. City lights draws 13 to 22% slower than Night on a test computer.
- 2026.12.25.0215: hexagons change size smoothly even in very fast zooms, and old county counts no longer stay on the Gravity map.
- 2026.12.25.0110: the map opens sooner (first picture 572 ms, was 1,069, in Firefox on a test computer), new places finish sooner, the data is smaller and Styles stripes no longer jump.
- 2026.12.25.0029: the Styles looks are drawn in a new way made for phones, not yet proven on one. Dragging them across a few states is a little slower (about 21 against 24 FPS on a test computer).
- 2026.12.25.0019: turning a phone sideways and two-finger zoom work again, and the map reopens by itself if the graphics stop. Styles on a phone held upright is still not fixed.
- 2026.12.25.0007: fixes pinch zoom with two fingers.
- 2026.12.24.2342: smoother close-ups. The worst jump over Philadelphia falls from 75% to 10%. A slow zoom out over Denver is rougher, 20% against 17%.
- 2026.12.24.2031: smoother zooms, with sudden jumps at least halved. On slow devices the Places zoom draws 4 to 7% fewer pictures.
- 2026.12.24.1924: first version in this repo. Source moved here unchanged from the working copy of the country map.
