"""Detect the first-run GPU gate that can make the game exit before a window."""

# The game exits with code 0 in about 15 seconds on the first run on a hybrid-GPU laptop
# when it launches on the integrated GPU. A minute is enough for a slow first launch.
QUIET_EXIT_SECONDS = 60


def quiet_exit_note(result, elapsed):
    """Return a troubleshooting note when the game exits cleanly before showing a window, else None.

    The launcher can see a clean exit, no window and no exception, but it cannot know why the game
    exited; the note is a hint, not a diagnosis. The stock executable can behave the same way.
    """
    if not result.get('launched') or result.get('timed_out') or result.get('stopped_for_RAM'):
        return None
    if result.get('exit_code_hex') != '0x00000000':
        return None
    if result.get('exceptions') or result.get('windows'):
        return None
    if elapsed >= QUIET_EXIT_SECONDS:
        return None
    return ('The game exited with code 0 before showing a window. On a hybrid-GPU laptop this is often the '
            'first-run GPU gate: the game launches on the integrated GPU and closes. Set the game\'s GPU '
            'preference to high performance (Windows Settings > System > Display > Graphics, add '
            'FalloutNV.exe, High performance; or HKCU\\Software\\Microsoft\\DirectX\\UserGpuPreferences '
            'with GpuPreference=2;) and run again. If the original exe behaves the same, this is the game\'s '
            'first-run gate, not the custom build.')