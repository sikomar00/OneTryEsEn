"""모델 목록 검사의 비교 규칙을 확인한다 (외부 네트워크 호출 없음)."""
import unittest
from unittest import mock

from scripts import check_models


class MissingModelsTest(unittest.TestCase):
    def test_all_present(self):
        self.assertEqual(check_models.missing_models(["a", "b"], {"a", "b", "c"}), [])

    def test_reports_missing_in_order_once(self):
        self.assertEqual(check_models.missing_models(["x", "a", "x", "y"], {"a"}), ["x", "y"])

    def test_ignores_empty_name(self):
        self.assertEqual(check_models.missing_models(["", "a"], {"a"}), [])


class MainTest(unittest.TestCase):
    def _fake(self, models, status):
        def fetch(url, timeout=20):
            if url == check_models.MODELS_URL:
                return {"data": [{"id": m} for m in models]}
            if isinstance(status, Exception):
                raise status
            return status
        return fetch

    def test_fails_when_fallback_model_gone(self):
        models = check_models.FALLBACK_MODELS[1:]
        with mock.patch.object(check_models, "fetch_json", self._fake(models, {"model": models[0]})), \
                mock.patch("builtins.print"):
            self.assertEqual(check_models.main(), 1)

    def test_fails_when_deployed_model_gone(self):
        models = list(check_models.FALLBACK_MODELS)
        with mock.patch.object(check_models, "fetch_json", self._fake(models, {"model": "old/model"})), \
                mock.patch("builtins.print"):
            self.assertEqual(check_models.main(), 1)

    def test_passes_when_status_unreachable(self):
        models = list(check_models.FALLBACK_MODELS)
        with mock.patch.object(check_models, "fetch_json", self._fake(models, OSError("down"))), \
                mock.patch("builtins.print"):
            self.assertEqual(check_models.main(), 0)


if __name__ == "__main__":
    unittest.main()
