"""
AuraTable - Chef's Journey
An interactive dining experience built with Python Arcade.

Run:      python main.py
Options:  python main.py --scene kitchen     (jump straight to a scene)
          python main.py --rebuild           (regenerate all assets)

Scenes: title, market, kitchen, service, feast, ending
"""
import argparse

import arcade

from auratable.assets.build import ensure_assets, build_all
from auratable.window import AuraTableWindow
from auratable.scenes import make_scene, SCENE_ORDER


def main():
    parser = argparse.ArgumentParser(description="AuraTable - Chef's Journey")
    parser.add_argument("--scene", choices=SCENE_ORDER, default="title", help="scene to start in")
    parser.add_argument("--rebuild", action="store_true", help="regenerate all images and sounds")
    args = parser.parse_args()

    # 1. Make sure the procedurally generated assets exist on disk
    if args.rebuild:
        build_all()
    else:
        ensure_assets()

    # 2. Open the window and show the first scene
    window = AuraTableWindow()
    window.show_view(make_scene(args.scene))
    arcade.run()


if __name__ == "__main__":
    main()
