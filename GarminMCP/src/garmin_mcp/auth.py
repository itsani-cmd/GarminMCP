"""One-time authentication flow for Garmin Connect."""

import getpass
import os
from pathlib import Path

from garminconnect import Garmin


TOKEN_DIR = Path.home() / ".garminconnect"


def main():
    """Authenticate with Garmin Connect and store OAuth tokens."""
    print("Garmin Connect Authentication")
    print("=" * 40)
    print(f"Tokens will be saved to: {TOKEN_DIR}")
    print()

    email = os.environ.get("GARMIN_EMAIL") or input("Garmin email: ")
    password = os.environ.get("GARMIN_PASSWORD") or getpass.getpass("Garmin password: ")

    print("\nAuthenticating...")
    try:
        TOKEN_DIR.mkdir(parents=True, exist_ok=True)
        client = Garmin(email, password)
        client.login(tokenstore=str(TOKEN_DIR))
        print(f"\nSuccess! Tokens saved to {TOKEN_DIR}")
        print("You can now use the garmin-mcp server.")
    except Exception as e:
        print(f"\nAuthentication failed: {e}")
        print("\nTroubleshooting:")
        print("  1. If rate limited (429): wait 15 minutes and try again")
        print("  2. If MFA enabled: log in via browser first, then retry")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
