from fastapi.testclient import TestClient

from app import app


def main() -> None:
    cases = [(0, 422), (1, 200), (100, 200), (101, 422)]
    failures = []

    # Inspect the HTTP response an API caller would receive if the app crashes.
    with TestClient(app, raise_server_exceptions=False) as client:
        for page_size, expected_status in cases:
            response = client.get("/items", params={"page_size": page_size})
            if response.status_code != expected_status:
                failures.append(
                    f"page_size={page_size}: expected HTTP {expected_status}, "
                    f"got {response.status_code}"
                )

    # Report every mismatch so Patch can give Ollama all the baseline failures.
    if failures:
        raise AssertionError("\n".join(failures))


if __name__ == "__main__":
    main()
