#!/bin/bash
set -e
cd "$(dirname "$0")"
if [ -d "$HOME/Applications/Xcode.app" ]; then
 export DEVELOPER_DIR="$HOME/Applications/Xcode.app/Contents/Developer"
fi
UE="${UE_ROOT:-/Users/Shared/Epic Games/UE_5.8}/Engine"
if [ ! -f Binaries/Mac/libUnrealEditor-PaperFlight.dylib ]; then
 "$UE/Build/BatchFiles/Mac/Build.sh" PaperFlightEditor Mac Development -Project="$PWD/PaperFlight.uproject"
fi
exec "$UE/Binaries/Mac/UnrealEditor.app/Contents/MacOS/UnrealEditor" "$PWD/PaperFlight.uproject" -game -AssetGatherAll=false -windowed -ResX=1600 -ResY=900 -NoSplash "$@"
