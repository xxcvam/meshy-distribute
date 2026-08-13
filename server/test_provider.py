import os
import unittest
from unittest.mock import patch

import provider


class TestProviderConfiguration(unittest.TestCase):
    def test_health_reports_state_without_echoing_configuration(self):
        values = {
            "AI_API_KEY": "local-test-secret",
            "AI_BASE_URL": "https://example.invalid/v1",
            "AI_MODEL": "vision-test",
        }
        with patch.dict(os.environ, values, clear=True):
            result = provider.health()
        self.assertEqual(
            result,
            {
                "ok": True,
                "configured": True,
                "custom_base_url": True,
                "model_configured": True,
            },
        )
        self.assertNotIn(values["AI_API_KEY"], str(result))
        self.assertNotIn(values["AI_BASE_URL"], str(result))
        self.assertNotIn(values["AI_MODEL"], str(result))

    def test_generate_fails_closed_when_configuration_is_missing(self):
        with patch.dict(os.environ, {}, clear=True):
            with self.assertRaises(provider.ConfigurationError):
                provider.generate("abc", "image/jpeg", "")


if __name__ == "__main__":
    unittest.main()
