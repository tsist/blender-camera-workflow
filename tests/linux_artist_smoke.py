"""Run in two fresh Linux Blender processes using a disposable installed profile.

blender --background --offline-mode --disable-autoexec --python-exit-code 41 \
  --python linux_artist_smoke.py -- build /absolute/new.blend
Repeat with "cold" in place of "build". Never point at an existing project.
"""
from pathlib import Path
import importlib
import sys

import bpy

phase, filename = sys.argv[sys.argv.index("--") + 1:]
out = Path(filename)
assert sys.platform == "linux" and out.is_absolute()
module = "camera_windows_static"
if phase == "build":
    assert not out.exists()
    assert bpy.ops.preferences.addon_enable(module=module) == {"FINISHED"}
    assert bpy.ops.preferences.addon_disable(module=module) == {"FINISHED"}
    assert not hasattr(bpy.types.Scene, "camera_live_shots")
    assert bpy.ops.preferences.addon_enable(module=module) == {"FINISHED"}
    bpy.ops.wm.save_userpref()
elif phase == "cold":
    assert module in bpy.context.preferences.addons
    bpy.ops.wm.open_mainfile(filepath=str(out), use_scripts=False)
else:
    raise ValueError(phase)
api = importlib.import_module(module + ".common")
try:
    api.qualified_runtime()
except ValueError as err:
    assert "requires Windows" in str(err)
else:
    raise AssertionError("Windows transaction should not admit Linux")
scene = bpy.context.scene
if phase == "build":
    assert bpy.ops.camera_windows_static.artist_shot(action="ADD") == {"FINISHED"}
    shot = scene.camera_live_shots[0]
    shot.first, shot.last = 1, 5
    assert bpy.ops.camera_windows_static.artist_lens(lens=65) == {"FINISHED"}
    scene.camera_artist_ui.subject = scene.objects["Cube"]
    assert bpy.ops.camera_windows_static.artist_motion() == {"FINISHED"}
    assert bpy.ops.wm.save_as_mainfile(filepath=str(out)) == {"FINISHED"}
assert len(scene.camera_live_shots) == 1 and scene.camera.data.lens == 65
candidate = scene.camera_artist_ui.comparison_camera
assert candidate is not None and candidate != scene.camera and candidate.animation_data.action
assert (candidate.animation_data.action.frame_range[0], candidate.animation_data.action.frame_range[1]) == (1, 5)
assert bpy.ops.camera_windows_static.check.get_rna_type() and bpy.ops.camera_ab.start.get_rna_type()
print("LINUX_CAMERA_ARTIST_PASS", phase, candidate.name)
