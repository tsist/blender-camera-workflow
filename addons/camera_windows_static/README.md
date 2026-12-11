# Camera Workflow 1.0 release candidate

Windows Blender 5.3.0 build 02f0899d78e3. Includes the Camera Live sequencer, EEVEE material preview, native Windows saved-copy transaction and the editable procedural camera module. CLI workers use the selected Blender and a new output. The native saved-cut command supports relative FILE textures and checks their bytes on independent reopen.

### Linux 5.3.0
The qualified Linux x86-64 build also registers the current in-scene shot table, lens and procedural camera controls. Saved-copy CHECK/APPLY and fixed-frame A/B still use the separate bounded Linux adapter from PR #1. Windows saved-copy workers and live preview controls are not enabled by this port. Use a clean saved work copy for a transaction. See the source distribution's addons/LINUX-LEGACY-WORKERS.md for the constraints.
