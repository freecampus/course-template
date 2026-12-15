import json
import struct
import subprocess
from pathlib import Path


def test_app_starts_in_its_own_site_and_has_mobile_icons() -> None:
    docs = Path(__file__).resolve().parents[1] / "docs"
    manifest = json.loads((docs / "manifest.webmanifest").read_text(encoding="utf-8"))
    assert manifest["display"] == "standalone"
    assert manifest["start_url"] == manifest["scope"] == "./"
    assert manifest["short_name"].startswith("FreeCampus")
    sizes = set()
    for icon in manifest["icons"]:
        png = (docs / icon["src"]).read_bytes()
        assert png.startswith(b"\x89PNG\r\n\x1a\n")
        width, height = struct.unpack(">II", png[16:24])
        assert icon["sizes"] == f"{width}x{height}"
        sizes.add(icon["sizes"])
    assert {"192x192", "512x512"} <= sizes


def test_install_link_waits_for_a_click_and_survives_dismissal() -> None:
    # Exercise the browser events without opening an operating-system dialog in CI.
    subprocess.run(["node", "-e", INSTALL_EVENTS], check=True)


INSTALL_EVENTS = """
const assert = require("node:assert/strict");
let worker;
const serviceWorker = { register: async (url) => { worker = url.href; } };
Object.defineProperty(global, "navigator", { value: { serviceWorker } });
const windowEvents = new EventTarget();
const display = Object.assign(new EventTarget(), { matches: false });
global.window = Object.assign(windowEvents, {
  matchMedia: () => display,
  isSecureContext: true,
});
const link = Object.assign(new EventTarget(), { tagName: "A" });
const button = Object.assign(new EventTarget(), { tagName: "BUTTON" });
global.document = {
  querySelectorAll: () => [link, button],
  querySelector: () => ({ href: "https://example.org/journey/manifest.webmanifest" }),
};
require("./docs/assets/install.js");
assert.equal(worker, "https://example.org/journey/sw.js");

async function run() {
  const click = () => link.dispatchEvent(new Event("click", { cancelable: true }));
  let prompts = 0;
  function offer(outcome) {
    const event = new Event("beforeinstallprompt", { cancelable: true });
    event.prompt = async () => { prompts++; };
    event.userChoice = Promise.resolve({ outcome });
    assert.equal(window.dispatchEvent(event), false);
  }

  assert.equal(link.hidden, false);
  assert.equal(button.hidden, true);
  assert.equal(click(), true); // Ordinary navigation to the guide.
  display.matches = true;
  display.dispatchEvent(new Event("change"));
  assert.equal(link.hidden, true);
  display.matches = false;
  display.dispatchEvent(new Event("change"));
  offer("dismissed");
  assert.equal(prompts, 0);
  assert.equal(button.hidden, false);
  assert.equal(click(), false);
  await new Promise(setImmediate);
  assert.equal(prompts, 1);
  assert.equal(button.hidden, true);
  assert.equal(link.hidden, false);
  assert.equal(click(), true);

  offer("accepted");
  assert.equal(click(), false);
  await new Promise(setImmediate);
  assert.equal(prompts, 2);
  assert.equal(link.hidden, true);
  assert.equal(button.hidden, true);
}
run().catch((error) => { console.error(error); process.exitCode = 1; });
"""
