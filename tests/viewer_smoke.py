"""Optional interaction checks using a local Chromium executable and its DOM dump."""

import argparse
import subprocess
import tempfile
from pathlib import Path

DEMO = Path(__file__).resolve().parents[1] / "examples/sample-board.html"

# Append a test driver to a disposable copy so no web server or browser library is needed.
DRIVER = """
<script>
window.addEventListener('load', () => {
  const get = id => document.getElementById(id);
  const check = (ok, message) => { if (!ok) throw new Error(message); };
  try {
    const view = get('viewport');
    check(!get('app').hidden && get('term-name').textContent === 'Segmented Control', 'initial selection');
    check(get('details').tabIndex === 0, 'inspector keyboard access');
    const point = (x, y) => {
      const box = get('overlay').getBoundingClientRect();
      return {clientX: box.left + x * box.width / 804, clientY: box.top + y * box.height / 1748,
              pointerType: 'mouse', isPrimary: true, pointerId: 1};
    };
    const hover = (x, y, expected) => {
      view.dispatchEvent(new PointerEvent('pointermove', point(x, y)));
      check(!get('tip').hidden && get('tip-name').textContent === expected, 'hit ' + expected);
    };
    hover(82, 150, 'Back Button');
    hover(41, 109, 'Backdrop Scrim');
    hover(14, 590, 'Hero Image');
    hover(260, 590, 'Bottom Sheet');
    hover(402, 1128, 'Focus Ring');
    hover(402, 1170, 'Segment');
    get('plus').click();
    hover(402, 1366, 'Slider Thumb');
    // Synthetic events have no OS pointer or clipboard privileges.
    view.setPointerCapture = () => {};
    const copies = [];
    Object.defineProperty(navigator, 'clipboard', { value: {writeText: s => copies.push(s)} });
    const send = (type, x, y) => view.dispatchEvent(new PointerEvent(type, point(x, y)));
    send('pointerdown', 402, 1366);
    send('pointerup', 402, 1366);
    check(copies.length === 1 && copies[0].includes('Touch Target / Hit Area > Slider Thumb'), 'copy path');
    send('pointerdown', 402, 1366);
    send('pointermove', 402, 1100);
    send('pointerup', 402, 1100);
    check(copies.length === 1, 'drag copied');
    hover(402, 1366, 'Slider Thumb');
    get('parent').click();
    check(get('term-name').textContent === 'Touch Target / Hit Area', 'parent navigation');
    get('fit').click();
    get('search').value = 'KnÓb';
    get('search').dispatchEvent(new Event('input'));
    check(get('total').textContent === '1 / 37' && get('term-name').textContent === 'Slider Thumb', 'alias search');
    get('outlines').click();
    check(document.querySelectorAll('#overlay.all .match').length === 1, 'filtered outlines');
    document.body.dataset.smoke = 'passed';
  } catch (err) {
    document.body.dataset.smoke = 'failed ' + err.message;
  }
});
</script>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("browser", help="Chrome or Chromium executable")
    parser.add_argument("flags", nargs=argparse.REMAINDER, help="additional browser flags")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as directory:
        folder = Path(directory)
        test = folder / "check.html"
        html = DEMO.read_text(encoding="utf-8")
        test.write_text(html.replace("</body>", DRIVER + "</body>"), encoding="utf-8")
        result = subprocess.run([
            args.browser, "--headless", "--disable-background-networking", "--disable-gpu",
            f"--user-data-dir={folder / 'profile'}", "--virtual-time-budget=4000", "--dump-dom",
            *args.flags, test.as_uri(),
        ], capture_output=True, encoding="utf-8", timeout=30)
        if result.returncode or '<body data-smoke="passed">' not in result.stdout:
            state = result.stdout.partition("<body")[2].split(">", 1)[0]
            raise SystemExit(result.stderr[-1000:] + "\n" + (state or "Missing test result"))
    print("Viewer interaction checks passed")


if __name__ == "__main__":
    main()
