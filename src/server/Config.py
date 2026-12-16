from src.server import FileManager
import os, json

ids_path = FileManager.resource_path("ids")
datapack_path = FileManager.resource_path("datapack/data")

with open(os.path.join(ids_path, "fish.json"), "r") as f:
    fish = json.load(f)
with open(os.path.join(ids_path, "gear.json"), "r") as f:
    gear = json.load(f)
with open(os.path.join(datapack_path, "idle-fishes/config.json")) as f:
    config_data = json.load(f)
starterpack = config_data["starterpack"]