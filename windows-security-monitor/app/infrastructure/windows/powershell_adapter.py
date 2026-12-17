import subprocess

from app.core.exceptions import DependencyError


class PowerShellAdapter:
    """Adapter for executing read-only PowerShell queries safely."""

    def execute(self, script: str, timeout_seconds: int = 10) -> str:
        try:
            result = subprocess.run(
                ["powershell", "-NoProfile", "-NonInteractive", "-Command", script],
                capture_output=True,
                text=True,
                timeout=timeout_seconds,
                check=False,
            )
            return result.stdout.strip()
        except FileNotFoundError:
            return '{"status": "powershell_unavailable"}'
        except subprocess.TimeoutExpired as exc:
            raise DependencyError("PowerShell query timed out") from exc
