"""Check the installed Codex app-server's model catalog without credentials."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


def main():
    binary, version, model = sys.argv[1:]
    actual = subprocess.check_output([binary, "--version"], text=True).strip()
    if actual != f"codex-cli {version}":
        raise RuntimeError(f"Unexpected Codex version: {actual}")

    with tempfile.TemporaryDirectory(dir=Path.home()) as home:
        env = {"HOME": home, "CODEX_HOME": home, "PATH": os.environ["PATH"]}
        messages = [
            {"id": 0, "method": "initialize",
             "params": {"clientInfo": {"name": "worker_release_check", "version": "1"}}},
            {"method": "initialized"},
            {"id": 1, "method": "model/list", "params": {"limit": 100}},
        ]
        with subprocess.Popen([binary, "app-server"], stdin=subprocess.PIPE,
                              stdout=subprocess.PIPE, text=True, env=env) as process:
            try:
                for message in messages:
                    process.stdin.write(json.dumps(message) + "\n")
                    process.stdin.flush()
                    if "id" not in message:
                        continue
                    for line in process.stdout:
                        response = json.loads(line)
                        if response.get("id") == message["id"]:
                            result = response["result"]
                            break
                    else:
                        raise RuntimeError("Codex app-server closed before replying")
                if not any(item["model"] == model for item in result["data"]):
                    raise RuntimeError(f"{model} missing from the bundled Codex catalog")
            finally:
                process.terminate()
    print(f"{actual}: {model} listed by app-server")


if __name__ == "__main__":
    main()
