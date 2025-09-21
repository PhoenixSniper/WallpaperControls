import subprocess
import sys
import os
from flowlauncher import FlowLauncher
from pathlib import Path

plugindir = Path.absolute(Path(__file__).parent)
paths = (".", "lib", "plugin")
sys.path = [str(plugindir / p) for p in paths] + sys.path

# Path to wallpaper_engine executable
WALLPAPER_PATH = r"E:\SteamLibrary\steamapps\common\wallpaper_engine\wallpaper64.exe"

PLUGIN_DIR = os.path.dirname(os.path.abspath(__file__))
ICON_DIR = os.path.join(PLUGIN_DIR, "icons")

class WallpaperControl(FlowLauncher):

    def query(self, query):
        actions = ["mute", "unmute", "play", "pause"]
        results = []

        if not query:
            search = actions
        else:
            search = [a for a in actions if a.startswith(query.lower())]

        for action in search:
            results.append({
                "Title": f"Wallpaper {action.capitalize()}",
                # "SubTitle": f"Send '{action}' command to Wallpaper Engine",
                "IcoPath": os.path.join(ICON_DIR, f"{action}.png"),
                "JsonRPCAction": {
                    "method": "run_command",
                    "parameters": [action],
                    "dontHideAfterAction": False
                }
            })

        return results

    def run_command(self, action):
        try:
            subprocess.Popen([WALLPAPER_PATH, "-control", action], shell=True)
        except Exception as e:
            return [{"Title": "Error", "SubTitle": str(e)}]


if __name__ == "__main__":
    WallpaperControl()
