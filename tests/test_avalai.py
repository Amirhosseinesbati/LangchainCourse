import unittest
from shared.avalai import settings, client_kwargs


class AvalAITests(unittest.TestCase):
    def test_default_is_offline(self):
        self.assertFalse(settings({}).live)

    def test_live_requires_key(self):
        with self.assertRaisesRegex(ValueError, 'AVALAI_API_KEY'):
            settings({'AVALAI_LIVE': '1'})

    def test_live_requires_explicit_opt_in(self):
        with self.assertRaisesRegex(RuntimeError, 'offline'):
            client_kwargs(settings({'AVALAI_API_KEY': 'test-only'}))

    def test_live_configuration(self):
        cfg = settings({'AVALAI_LIVE': '1', 'AVALAI_API_KEY': 'test-only'})
        self.assertEqual(client_kwargs(cfg), {'api_key': 'test-only', 'base_url': 'https://api.avalai.ir/v1', 'timeout': 30.0, 'max_retries': 0})

    def test_untrusted_endpoint_rejected(self):
        with self.assertRaisesRegex(ValueError, 'AVALAI_BASE_URL'):
            settings({'AVALAI_BASE_URL': 'https://example.com/v1'})

    def test_key_not_in_repr(self):
        self.assertNotIn('test-only', repr(settings({'AVALAI_API_KEY': 'test-only'})))

    def test_model_overrides(self):
        cfg = settings({'AVALAI_MODEL': 'example-chat', 'AVALAI_EMBEDDING_MODEL': 'example-embedding'})
        self.assertEqual((cfg.model, cfg.embedding_model), ('example-chat', 'example-embedding'))

    def test_invalid_live_value_rejected(self):
        with self.assertRaisesRegex(ValueError, 'AVALAI_LIVE'):
            settings({'AVALAI_LIVE': 'maybe'})
