# Paper Flight · World Runner

Can you fly a folded paper plane through 30 gold rings in one minute?

![Six stages from the browser game](stages.jpg)

## Play offline

Download the [latest release](https://github.com/CJIMENZ/paper-flight/releases/latest), extract the browser ZIP and open **index.html** in a recent WebGL 2 browser. Everything runs locally. No account, package install or server needed. On a phone, use landscape mode.

Launch with Space. Tap W or Up to climb and S or Down to dive. Release to level out. In the browser, drag to set the target height. P pauses and R restarts. Cross the ring with the center fold. A miss breaks your streak but lets the flight continue. The browser keeps your high score locally.

## Unreal Engine 5.8

Install the engine and a compatible C++ toolchain separately. Build the PaperFlightEditor Development target, then run PaperFlight.uproject in standalone game mode with -AssetGatherAll=false. On Mac, run `bash Play.command` from the repo. Set UE_ROOT if your engine install lives elsewhere. Rebuild the target after editing C++. This is a source project for editor standalone play. No cooked engine or packaged game is included.

Pass `-FlightDemo` with standalone -game for an automated 24-step-per-second simulation that saves six test images in Saved and exits. The optional -FlightCapture writes every frame and requires additional disk space.

Run `python3 Tools/check.py` to check the level data, soundtrack and ring placement.

## Make your own route

* Edit the scenery in Tools/worlds.py and run `python3 Tools/bake.py`. It outputs Content/route.csv for Unreal and Web/route.js for Three.js. The generator evaluates the local worlds.py file, so review changes from forks before running it.
* Change the 30 heights in Web/game.js and Source/PaperFlight/FlightMode.cpp together. Ring one arrives at 1 second, then one every 2 seconds. Keep each center between 1.3 and 5.3 metres.
* Regenerate the original mono soundtrack with `(cd Content && python3 ../Tools/score.py)` on a little-endian machine. Keep the 24 kHz 16-bit mono WAV format for Unreal.
* Try a new skyline, a different score or a harder last five rings. Share your fork and your best run.

The six sets and synthesized music come from our original World Runner film project. This game adapts the scenery for flight. The two clients share the route and score and render independently.

## License

The included game code, procedural set descriptions and generated music are MIT licensed. Three.js retains its own [MIT notice](Web/THREE-LICENSE.txt). Unreal Engine and its built-in primitives and materials are separate dependencies and remain subject to Epic's terms.
