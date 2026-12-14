"""Check dependency floors without installing packages or importing the application."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


def version(value):
    match = re.fullmatch(r"[~^]?(\d+(?:\.\d+)*)(?:\.Final|\.RELEASE)?", value)
    if not match:
        raise ValueError(f"Expected a numeric release, got {value!r}")
    return tuple(map(int, match[1].split(".")))


def check_lock(path, package, previous, floor):
    # Match every selector group, including scoped and nested dependencies.
    text = (ROOT / path).read_text(encoding="utf-8")
    pattern = rf'^"?{re.escape(package)}@[^\n]+:\n  version "([^"]+)"'
    releases = re.findall(pattern, text, re.MULTILINE)
    if previous in releases:
        raise AssertionError(f"{path} still resolves {package}@{previous}")
    return [v for v in releases if version(v) >= version(floor)]


class DependencySecurity(unittest.TestCase):
    def test_body_pix_yarn_lock_decode_uri_component(self):
        values = check_lock("body-pix/yarn.lock", "decode-uri-component", "0.2.0", "0.2.2")
        self.assertTrue(values, "Missing body-pix/yarn.lock decode-uri-component")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.2.2"))

    def test_body_pix_yarn_lock_karma(self):
        values = check_lock("body-pix/yarn.lock", "karma", "4.2.0", "6.3.16")
        self.assertTrue(values, "Missing body-pix/yarn.lock karma")
        for value in values:
            self.assertGreaterEqual(version(value), version("6.3.16"))

    def test_body_pix_yarn_lock_follow_redirects(self):
        values = check_lock("body-pix/yarn.lock", "follow-redirects", "1.9.0", "1.14.8")
        self.assertTrue(values, "Missing body-pix/yarn.lock follow-redirects")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.14.8"))

    def test_body_pix_yarn_lock_path_parse(self):
        values = check_lock("body-pix/yarn.lock", "path-parse", "1.0.6", "1.0.7")
        self.assertTrue(values, "Missing body-pix/yarn.lock path-parse")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.0.7"))

    def test_body_pix_yarn_lock_glob_parent(self):
        values = check_lock("body-pix/yarn.lock", "glob-parent", "5.1.0", "5.1.2")
        self.assertTrue(values, "Missing body-pix/yarn.lock glob-parent")
        for value in values:
            self.assertGreaterEqual(version(value), version("5.1.2"))

    def test_body_pix_yarn_lock_hosted_git_info(self):
        values = check_lock("body-pix/yarn.lock", "hosted-git-info", "2.7.1", "2.8.9")
        self.assertTrue(values, "Missing body-pix/yarn.lock hosted-git-info")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.8.9"))

    def test_body_pix_yarn_lock_lodash(self):
        values = check_lock("body-pix/yarn.lock", "lodash", "4.17.15", "4.17.21")
        self.assertTrue(values, "Missing body-pix/yarn.lock lodash")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.17.21"))

    def test_body_pix_yarn_lock_handlebars(self):
        values = check_lock("body-pix/yarn.lock", "handlebars", "4.4.5", "4.7.7")
        self.assertTrue(values, "Missing body-pix/yarn.lock handlebars")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.7.7"))

    def test_body_pix_yarn_lock_y18n(self):
        values = check_lock("body-pix/yarn.lock", "y18n", "3.2.1", "3.2.2")
        self.assertTrue(values, "Missing body-pix/yarn.lock y18n")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.2.2"))

    def test_body_pix_yarn_lock_http_proxy(self):
        values = check_lock("body-pix/yarn.lock", "http-proxy", "1.18.0", "1.18.1")
        self.assertTrue(values, "Missing body-pix/yarn.lock http-proxy")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.18.1"))

    def test_body_pix_yarn_lock_elliptic(self):
        values = check_lock("body-pix/yarn.lock", "elliptic", "6.5.1", "6.5.3")
        self.assertTrue(values, "Missing body-pix/yarn.lock elliptic")
        for value in values:
            self.assertGreaterEqual(version(value), version("6.5.3"))

    def test_coco_ssd_yarn_lock_decode_uri_component(self):
        values = check_lock("coco-ssd/yarn.lock", "decode-uri-component", "0.2.0", "0.2.2")
        self.assertTrue(values, "Missing coco-ssd/yarn.lock decode-uri-component")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.2.2"))

    def test_coco_ssd_yarn_lock_path_parse(self):
        values = check_lock("coco-ssd/yarn.lock", "path-parse", "1.0.6", "1.0.7")
        self.assertTrue(values, "Missing coco-ssd/yarn.lock path-parse")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.0.7"))

    def test_coco_ssd_yarn_lock_hosted_git_info(self):
        values = check_lock("coco-ssd/yarn.lock", "hosted-git-info", "2.7.1", "2.8.9")
        self.assertTrue(values, "Missing coco-ssd/yarn.lock hosted-git-info")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.8.9"))

    def test_coco_ssd_yarn_lock_lodash(self):
        values = check_lock("coco-ssd/yarn.lock", "lodash", "4.17.14", "4.17.21")
        self.assertTrue(values, "Missing coco-ssd/yarn.lock lodash")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.17.21"))

    def test_coco_ssd_yarn_lock_y18n(self):
        values = check_lock("coco-ssd/yarn.lock", "y18n", "3.2.1", "3.2.2")
        self.assertTrue(values, "Missing coco-ssd/yarn.lock y18n")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.2.2"))

    def test_coco_ssd_yarn_lock_mixin_deep(self):
        values = check_lock("coco-ssd/yarn.lock", "mixin-deep", "1.3.1", "1.3.2")
        self.assertTrue(values, "Missing coco-ssd/yarn.lock mixin-deep")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.3.2"))

    def test_deeplab_yarn_lock_terser(self):
        values = check_lock("deeplab/yarn.lock", "terser", "4.3.9", "4.8.1")
        self.assertTrue(values, "Missing deeplab/yarn.lock terser")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.8.1"))

    def test_deeplab_yarn_lock_tar(self):
        values = check_lock("deeplab/yarn.lock", "tar", "4.4.13", "4.4.19")
        self.assertTrue(values, "Missing deeplab/yarn.lock tar")
        for value in values:
            self.assertGreaterEqual(version(value), version("4.4.19"))

    def test_deeplab_yarn_lock_path_parse(self):
        values = check_lock("deeplab/yarn.lock", "path-parse", "1.0.6", "1.0.7")
        self.assertTrue(values, "Missing deeplab/yarn.lock path-parse")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.0.7"))

    def test_deeplab_yarn_lock_hosted_git_info(self):
        values = check_lock("deeplab/yarn.lock", "hosted-git-info", "2.8.5", "2.8.9")
        self.assertTrue(values, "Missing deeplab/yarn.lock hosted-git-info")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.8.9"))

    def test_deeplab_yarn_lock_y18n(self):
        values = check_lock("deeplab/yarn.lock", "y18n", "3.2.1", "3.2.2")
        self.assertTrue(values, "Missing deeplab/yarn.lock y18n")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.2.2"))

    def test_deeplab_yarn_lock_ini(self):
        values = check_lock("deeplab/yarn.lock", "ini", "1.3.5", "1.3.8")
        self.assertTrue(values, "Missing deeplab/yarn.lock ini")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.3.8"))

    def test_yarn_lock_shelljs(self):
        values = check_lock("yarn.lock", "shelljs", "0.8.2", "0.8.5")
        self.assertTrue(values, "Missing yarn.lock shelljs")
        for value in values:
            self.assertGreaterEqual(version(value), version("0.8.5"))

    def test_yarn_lock_path_parse(self):
        values = check_lock("yarn.lock", "path-parse", "1.0.5", "1.0.7")
        self.assertTrue(values, "Missing yarn.lock path-parse")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.0.7"))

    def test_yarn_lock_hosted_git_info(self):
        values = check_lock("yarn.lock", "hosted-git-info", "2.6.0", "2.8.9")
        self.assertTrue(values, "Missing yarn.lock hosted-git-info")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.8.9"))

    def test_yarn_lock_y18n(self):
        values = check_lock("yarn.lock", "y18n", "3.2.1", "3.2.2")
        self.assertTrue(values, "Missing yarn.lock y18n")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.2.2"))

    def test_blazeface_yarn_lock_path_parse(self):
        values = check_lock("blazeface/yarn.lock", "path-parse", "1.0.6", "1.0.7")
        self.assertTrue(values, "Missing blazeface/yarn.lock path-parse")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.0.7"))

    def test_blazeface_yarn_lock_hosted_git_info(self):
        values = check_lock("blazeface/yarn.lock", "hosted-git-info", "2.7.1", "2.8.9")
        self.assertTrue(values, "Missing blazeface/yarn.lock hosted-git-info")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.8.9"))

    def test_blazeface_yarn_lock_y18n(self):
        values = check_lock("blazeface/yarn.lock", "y18n", "3.2.1", "3.2.2")
        self.assertTrue(values, "Missing blazeface/yarn.lock y18n")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.2.2"))

    def test_facemesh_yarn_lock_path_parse(self):
        values = check_lock("facemesh/yarn.lock", "path-parse", "1.0.6", "1.0.7")
        self.assertTrue(values, "Missing facemesh/yarn.lock path-parse")
        for value in values:
            self.assertGreaterEqual(version(value), version("1.0.7"))

    def test_facemesh_yarn_lock_hosted_git_info(self):
        values = check_lock("facemesh/yarn.lock", "hosted-git-info", "2.7.1", "2.8.9")
        self.assertTrue(values, "Missing facemesh/yarn.lock hosted-git-info")
        for value in values:
            self.assertGreaterEqual(version(value), version("2.8.9"))

    def test_facemesh_yarn_lock_y18n(self):
        values = check_lock("facemesh/yarn.lock", "y18n", "3.2.1", "3.2.2")
        self.assertTrue(values, "Missing facemesh/yarn.lock y18n")
        for value in values:
            self.assertGreaterEqual(version(value), version("3.2.2"))


if __name__ == "__main__":
    unittest.main()
