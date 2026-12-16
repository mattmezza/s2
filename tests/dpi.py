"""Verify scaled paint, pointer input, and capture pixels on a private X11 server."""
import os
from pathlib import Path
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]


def check_dpi(directory, env, dpi, scale):
    def xdo(*args):
        return subprocess.check_output(['xdotool', *map(str, args)], env=env,
                                       text=True, timeout=5).strip()

    def click(x, y):
        xdo('mousemove', round(x * scale), round(y * scale), 'click', 1)

    subprocess.run(['xprop', '-root', '-f', 'RESOURCE_MANAGER', '8s',
                    '-set', 'RESOURCE_MANAGER', f'Xft.dpi: {dpi}'], env=env, check=True)
    output = directory / f'edited-{dpi}.png'
    source = directory / 'input.png'
    with subprocess.Popen([ROOT / 's2', '-i', source, '-o', output], env=env) as app:
        try:
            window = xdo('search', '--sync', '--onlyvisible', '--name', '^s2$').splitlines()[0]
            geometry = xdo('getwindowgeometry', '--shell', window)
            assert f'WIDTH={round(720 * scale)}' in geometry.splitlines(), geometry
            xdo('windowfocus', window, 'windowsize', window, round(800 * scale), round(530 * scale))
            time.sleep(.15)

            # The 800-logical-pixel window uses a two-row toolbar. The color
            # popup's first swatch should be painted white and clickable.
            click(168, 112)
            time.sleep(.1)
            crop = f'1x1+{round(556 * scale)}+{round(214 * scale)}'
            pixel = subprocess.check_output(['import', '-window', window, '-crop', crop,
                                             '-depth', '8', 'rgb:-'], env=env)
            assert pixel == b'\xff\xff\xff', (dpi, pixel)
            click(556, 214)

            # Both footer dialogs must consume Ctrl+S until dismissed.
            click(756, 492)
            xdo('key', 'ctrl+s')
            time.sleep(.1)
            assert app.poll() is None and not output.exists(), f'About missed at {dpi} DPI'
            xdo('key', 'Escape')
            click(720, 492)
            xdo('key', 'ctrl+s')
            time.sleep(.1)
            assert app.poll() is None and not output.exists(), f'Help missed at {dpi} DPI'
            xdo('key', 'Escape')

            click(360, 48)  # Rectangle tool.
            left, top = round(400 * scale) - 160, round(298 * scale) - 90
            xdo('mousemove', left + 40, top + 40, 'mousedown', 1,
                'mousemove', left + 110, top + 105, 'mouseup', 1)
            xdo('key', 'ctrl+s')
            assert app.wait(timeout=5) == 0
        finally:
            if app.poll() is None:
                app.terminate()
    pixel = subprocess.check_output(['convert', output, '-crop', '1x1+40+72',
                                     '-depth', '8', 'rgb:-'], env=env)
    assert pixel == b'\xff\xff\xff', (dpi, pixel)
    return output.read_bytes()


with tempfile.TemporaryDirectory(prefix='s2-dpi-') as tmp:
    directory = Path(tmp)
    display = directory / 'display'
    with display.open('w') as out:
        server = subprocess.Popen(['Xvfb', '-displayfd', str(out.fileno()), '-noreset',
                                   '-screen', '0', '3840x2160x24'], pass_fds=(out.fileno(),))
    try:
        for _ in range(100):
            if display.read_text().strip():
                break
            time.sleep(.05)
        assert display.read_text().strip(), 'Xvfb did not start'
        env = dict(os.environ, DISPLAY=':' + display.read_text().strip(),
                   XDG_CONFIG_HOME=tmp, XENVIRONMENT=str(directory / 'xresources'))
        subprocess.run(['convert', '-size', '320x180', 'xc:black', directory / 'input.png'],
                       env=env, check=True)
        standard = check_dpi(directory, env, 96, 1)
        assert check_dpi(directory, env, 144, 1.5) == standard
        assert check_dpi(directory, env, 384, 4) == standard
        print('PASS: 1×, 1.5× and 4× X11 scaling, pointer input, and identical exports')
    finally:
        server.terminate()
        server.wait(timeout=5)
