from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ContractBaselineTests(unittest.TestCase):
    def load_schema(self, name: str) -> dict:
        path = ROOT / "contracts" / "schemas" / name
        with path.open(encoding="utf-8") as handle:
            schema = json.load(handle)
        self.assertEqual(schema.get("$schema"), "https://json-schema.org/draft/2020-12/schema")
        self.assertIsInstance(schema.get("required"), list)
        return schema

    def test_event_envelope_has_tenant_and_idempotency(self):
        schema = self.load_schema("event-envelope-v1.schema.json")
        self.assertIn("tenantId", schema["required"])
        self.assertIn("idempotencyKey", schema["required"])
        self.assertIn("payload", schema["required"])

    def test_agent_command_is_scoped_signed_and_expiring(self):
        schema = self.load_schema("agent-command-v1.schema.json")
        for field in ("tenantId", "agentId", "issuedAt", "expiresAt", "nonce", "scope", "signature"):
            self.assertIn(field, schema["required"])
        self.assertIn("migration.apply", schema["properties"]["operation"]["enum"])

    def test_backup_manifest_distinguishes_metadata_from_physical(self):
        schema = self.load_schema("backup-manifest-v1.schema.json")
        self.assertEqual(
            set(schema["properties"]["backupKind"]["enum"]),
            {"full", "incremental", "logical", "physical", "metadata"},
        )
        self.assertIn("manifestDigest", schema["required"])
        self.assertIn("encryption", schema["required"])

    def test_sync_batch_has_checkpoint_and_event_list(self):
        schema = self.load_schema("sync-batch-v1.schema.json")
        for field in ("tenantId", "agentId", "fromCheckpoint", "toCheckpoint", "events"):
            self.assertIn(field, schema["required"])

    def test_openapi_covers_nine_streams(self):
        text = (ROOT / "contracts" / "openapi-v1.yaml").read_text(encoding="utf-8")
        for route in (
            "/session", "/tenants", "/projects", "/agents/enrollments",
            "/metadata/discovery", "/jobs/{jobId}", "/backups",
            "/sync/ingest", "/catalog/assets", "/operations/incidents", "/services",
        ):
            self.assertIn(route, text)
        self.assertIn("must authorize membership", text)
        self.assertIn("Idempotency-Key", text)

    def test_traceability_covers_56_plan_areas_and_36_documents(self):
        text = (ROOT / "docs" / "requirements-traceability.md").read_text(encoding="utf-8")
        area_ids = re.findall(r"^\| DB-\d{3} \|", text, flags=re.MULTILINE)
        section = text.split("## ۴. ردیابی ۳۶ سند تخصصی", 1)[1].split("## ۵.", 1)[0]
        docs = re.findall(r"^\| ([a-z0-9-]+\.md) \|", section, flags=re.MULTILINE)
        self.assertEqual(len(area_ids), 56)
        self.assertEqual(len(docs), 36)
        self.assertEqual(len(set(docs)), 36)


if __name__ == "__main__":
    unittest.main(verbosity=2)
