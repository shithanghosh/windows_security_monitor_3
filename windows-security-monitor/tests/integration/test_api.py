from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoints() -> None:
    assert client.get("/api/v1/health/live").status_code == 200
    assert client.get("/api/v1/health/ready").status_code == 200


def test_end_to_end_scan_and_report() -> None:
    scan_resp = client.post(
        "/api/v1/scans/start", headers={"X-Correlation-Id": "COR-TEST-001"}
    )
    assert scan_resp.status_code == 200
    body = scan_resp.json()
    assert body["status"] == "COMPLETED"
    assert body["findings_count"] >= 1

    report_resp = client.get("/api/v1/reports/latest")
    assert report_resp.status_code == 200
    assert report_resp.json()["total_findings"] >= 1
