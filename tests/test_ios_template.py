"""Tests for the edits gdcpps makes to Godot's iOS Xcode template."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import ios

# The end of Godot 4.7.2's misc/dist/apple_embedded_xcode/godot_apple_embedded/godot_apple_embedded-Info.plist.
TEMPLATE_END_4_7 = """\t$plist_launch_screen_name
\t<key>CADisableMinimumFrameDurationOnPhone</key><true/>
\t<key>UIApplicationSceneManifest</key>
\t<dict>
\t\t<key>UIApplicationSupportsMultipleScenes</key><false/>
\t\t<key>UISceneConfigurations</key>
\t\t<dict>
\t\t\t<key>UIWindowSceneSessionRoleApplication</key>
\t\t\t<array>
\t\t\t\t<dict>
\t\t\t\t\t<key>UISceneConfigurationName</key>
\t\t\t\t\t<string>Default Configuration</string>
\t\t\t\t</dict>
\t\t\t</array>
\t\t</dict>
\t</dict>
</dict>
</plist>
"""

EXPECTED_END_4_7 = """\t$plist_launch_screen_name
\t<key>CADisableMinimumFrameDurationOnPhone</key><true/>
\t<key>UIApplicationSceneManifest</key>
\t<dict>
\t\t<key>UIApplicationSupportsMultipleScenes</key><false/>
\t</dict>
</dict>
</plist>
"""

# The same end in Godot 4.8: export placeholders, one of them inside the scene entry.
TEMPLATE_END = """\t$plist_launch_screen_name
\t<key>CADisableMinimumFrameDurationOnPhone</key><true/>
\t<key>UIApplicationSceneManifest</key>
\t<dict>
\t\t$application_scene_manifest_default_session_role
\t\t<key>UIApplicationSupportsMultipleScenes</key>$application_supports_multiple_scenes
\t\t<key>UISceneConfigurations</key>
\t\t<dict>
\t\t\t<key>UIWindowSceneSessionRoleApplication</key>
\t\t\t<array>
\t\t\t\t<dict>
\t\t\t\t\t<key>UISceneConfigurationName</key>
\t\t\t\t\t<string>Default Configuration</string>
\t\t\t\t</dict>
\t\t\t</array>
\t\t\t$application_scene_manifest_immersive_configuration
\t\t</dict>
\t</dict>
    $hand_tracking_usage_description
    $accessory_tracking_usage_description
</dict>
</plist>
"""

EXPECTED_END = """\t$plist_launch_screen_name
\t<key>CADisableMinimumFrameDurationOnPhone</key><true/>
\t<key>UIApplicationSceneManifest</key>
\t<dict>
\t\t$application_scene_manifest_default_session_role
\t\t<key>UIApplicationSupportsMultipleScenes</key>$application_supports_multiple_scenes
\t</dict>
    $hand_tracking_usage_description
    $accessory_tracking_usage_description
</dict>
</plist>
"""


class SceneConfigurationTest(unittest.TestCase):
    def test_scene_configurations_are_dropped_and_the_manifest_kept(self):
        self.assertEqual(ios.drop_scene_configurations(TEMPLATE_END), EXPECTED_END)

    def test_the_4_7_template_end_is_handled_too(self):
        self.assertEqual(ios.drop_scene_configurations(TEMPLATE_END_4_7), EXPECTED_END_4_7)

    def test_a_plist_without_them_is_unchanged(self):
        self.assertEqual(ios.drop_scene_configurations(EXPECTED_END), EXPECTED_END)

    def test_the_real_template_matches(self):
        # When the pinned Godot source is at hand, its plist must lose the entry.
        for plist in Path(__file__).resolve().parents[2].glob(
            "*/deps/godot/misc/dist/apple_embedded_xcode/" + str(ios.TEMPLATE_PLIST)
        ):
            text = ios.drop_scene_configurations(plist.read_text(encoding="utf-8"))
            self.assertNotIn("UISceneConfigurations", text, plist)
            self.assertIn("UIApplicationSupportsMultipleScenes", text, plist)


if __name__ == "__main__":
    unittest.main()
