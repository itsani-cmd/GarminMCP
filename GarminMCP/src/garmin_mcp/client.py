"""Garmin Connect client wrapper."""

from pathlib import Path

from garminconnect import Garmin


TOKEN_DIR = Path.home() / ".garminconnect"


def get_client() -> Garmin:
    """Get an authenticated Garmin Connect client."""
    token_file = TOKEN_DIR / "garmin_tokens.json"
    if not token_file.exists():
        raise RuntimeError(
            "No Garmin tokens found. Run 'garmin-mcp-auth' first to authenticate."
        )

    client = Garmin()
    client.login(tokenstore=str(TOKEN_DIR))
    return client
