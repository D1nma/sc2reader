import unittest

from sc2reader.resources import Replay


def datapack_for(build):
    replay = Replay.__new__(Replay)
    replay.registered_datapacks = []
    replay.register_default_datapacks()
    replay.expansion = "LotV"
    replay.build = build
    return replay._get_datapack().id


class TestDatapackRanges(unittest.TestCase):
    def test_builds_from_95122_use_the_5_0_15_ability_ids(self):
        # 5.0.15 started at build 95122; the 89720 datapack lacks its ability IDs.
        for build in (95122, 95299, 95405, 95435, 96314, 96516, 96591):
            with self.subTest(build=build):
                self.assertEqual(datapack_for(build), "96883")

    def test_neighbouring_ranges_unchanged(self):
        self.assertEqual(datapack_for(95121), "89720")
        self.assertEqual(datapack_for(96592), "96592")
        self.assertEqual(datapack_for(96882), "96592")
        self.assertEqual(datapack_for(96883), "96883")
        self.assertEqual(datapack_for(97364), "97364")


if __name__ == "__main__":
    unittest.main()
