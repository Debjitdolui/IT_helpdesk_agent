"""Mock IT helpdesk database using Python dictionaries."""

SOLUTIONS: dict[str, str] = {
    "vpn": (
        "1. Restart the VPN client.\n"
        "2. Check your internet connection.\n"
        "3. Re-authenticate with your corporate SSO credentials.\n"
        "4. If the issue persists, switch to a secondary VPN gateway."
    ),
    "wifi": (
        "1. Turn Wi-Fi off and back on.\n"
        "2. Forget the corporate Wi-Fi network and reconnect.\n"
        "3. Restart your laptop if you cannot obtain an IP address.\n"
        "4. Verify whether other devices can connect to the same network."
    ),
    "outlook": (
        "1. Restart Outlook in safe mode (outlook.exe /safe).\n"
        "2. Check your internet connection and Outlook service status.\n"
        "3. Clear the Outlook cache or recreate your mail profile if sync fails.\n"
        "4. Re-enter your account password if prompted."
    ),
    "password": (
        "1. Visit the self-service password reset portal.\n"
        "2. Complete MFA verification to unlock or reset your account.\n"
        "3. Wait 5 minutes for the new password to sync across devices.\n"
        "4. Update saved passwords in your browser and VPN client."
    ),
    "laptop": (
        "1. Hold the power button for 10 seconds to perform a hard shutdown.\n"
        "2. Disconnect all external peripherals and docking stations.\n"
        "3. Plug in the charger and verify the power LED turns on.\n"
        "4. Power on the laptop again; if it still won't boot, create a support ticket."
    ),
}

TICKETS: dict[str, dict[str, str]] = {
    "INC1001": {
        "issue": "Laptop not starting",
        "status": "Open",
    },
    "INC1002": {
        "issue": "VPN keeps disconnecting every 10 minutes",
        "status": "In Progress",
    },
    "INC1003": {
        "issue": "Unable to access shared network drive",
        "status": "Resolved",
    },
}

SERVICES: dict[str, str] = {
    "vpn": "Operational",
    "wifi": "Operational",
    "outlook": "Down",
    "teams": "Degraded Performance",
}
