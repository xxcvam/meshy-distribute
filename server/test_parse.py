import unittest

from parse import extract_json, normalize, parse_result


class TestExtractJson(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(extract_json('{"a": 1}'), {"a": 1})

    def test_fenced(self):
        self.assertEqual(extract_json('```json\n{"a": 1}\n```'), {"a": 1})

    def test_surrounding_prose(self):
        self.assertEqual(extract_json('Result:\n{"a": 1}\nEnd.'), {"a": 1})


class TestNormalize(unittest.TestCase):
    FULL = (
        '{"brief":"b","review_notes":["check rights"],'
        '"x":{"body":"hi","hashtags":"#3D","alt":"a","reply_chip":"r","counter_chip":"c"},'
        '"instagram":{"caption":"cap","hashtags":"#x","alt":"a","chips":["one","two"]},'
        '"youtube":{"title":"t","desc":"d","alt":"a","chips":["k"]},'
        '"xiaohongshu":{"title":"标题","body":"正文","hashtags":"#AI","alt":"描述"}}'
    )

    def test_full_shape(self):
        result = parse_result(self.FULL)
        self.assertEqual(result["x"]["handle"], "@MeshyAI")
        self.assertEqual(result["x"]["body"], "hi")
        self.assertEqual(result["instagram"]["chips"], ["one", "two"])
        self.assertEqual(result["youtube"]["channel"], "Meshy")
        self.assertEqual(result["xiaohongshu"]["title"], "标题")
        self.assertEqual(result["review_notes"], ["check rights"])

    def test_missing_platforms_are_safe(self):
        result = parse_result('{"brief":"x"}')
        self.assertEqual(result["x"]["body"], "")
        self.assertEqual(result["instagram"]["chips"], [])
        self.assertEqual(result["youtube"]["title"], "")
        self.assertEqual(result["xiaohongshu"]["body"], "")
        self.assertEqual(result["review_notes"], [])

    def test_lists_coerce_scalars_and_drop_complex_values(self):
        result = normalize({"youtube": {"chips": ["a", 1, 2.5, None, {"x": 1}]}})
        self.assertEqual(result["youtube"]["chips"], ["a", "1", "2.5"])


if __name__ == "__main__":
    unittest.main()
