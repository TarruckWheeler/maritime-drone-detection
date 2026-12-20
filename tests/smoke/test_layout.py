"""Confirm the directories requested in issue #1 survive checkout."""

import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
LAYOUT = {
    "src": ("detection", "training", "deployment", "monitoring", "utils"),
    "models": ("trained", "quantized", "edge-optimized"),
    "data": ("sample_images", "restricted_zones", "vessel_registry"),
    "tests": ("unit", "integration", "load", "smoke"),
    "docs": ("api", "deployment", "user-guide"),
    "kubernetes": ("base", "overlays"),
    "monitoring": ("dashboards", "alerts", "prometheus", "grafana"),
    "edge": ("jetson", "coral", "intel-ncs"),
    "scripts": (),
    "configs": (),
    "examples": (),
    "notebooks": (),
    "tools": (),
    "deployment": (),
    "training": (),
}


class LayoutTests(unittest.TestCase):
    def test_project_directories(self):
        for parent, children in LAYOUT.items():
            for child in ("", *children):
                path = Path(parent) / child
                with self.subTest(directory=str(path)):
                    self.assertTrue((ROOT / path).is_dir(), f"Missing directory: {path}")
