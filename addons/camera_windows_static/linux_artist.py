"""Register only in-process, platform-independent shot controls on qualified Linux.

Windows copy/preview services are deliberately not registered here.
"""
import bpy
from . import artist_ui, common

_classes = []
_shots = None
_artist = False


def register():
    global _shots, _artist
    live, _, _ = common.load_native()
    selected = (live.CAMERA_LIVE_REBUILT_PG_shot, live.CAMERA_LIVE_REBUILT_OT_add_shot,
                live.CAMERA_LIVE_REBUILT_OT_remove_shot)
    if (_classes or hasattr(bpy.types.Scene, "camera_live_shots")
            or hasattr(bpy.types.Scene, artist_ui._PROPERTY)
            or any(live.registered_class(cls) is not None for cls in selected + artist_ui._CLASSES)):
        raise RuntimeError("Disable the conflicting camera provider first")
    try:
        for cls in selected:
            bpy.utils.register_class(cls)
            _classes.append(cls)
        bpy.types.Scene.camera_live_shots = bpy.props.CollectionProperty(type=selected[0])
        _shots = bpy.types.Scene.camera_live_shots
        artist_ui.register()
        _artist = True
    except Exception:
        unregister()
        raise


def unregister():
    global _shots, _artist
    if _artist:
        artist_ui.unregister()
        _artist = False
    if _shots is not None:
        if getattr(bpy.types.Scene, "camera_live_shots", None) is _shots:
            del bpy.types.Scene.camera_live_shots
        _shots = None
    while _classes:
        bpy.utils.unregister_class(_classes.pop())
