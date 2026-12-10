---
name: connect-vpn
description: Check, connect, or reconnect the work VPN on this Mac when the user asks about Surfshark, Appgate SDP, or the work VPN. Connect Surfshark to Kazakhstan first, then Appgate. Hand authentication to the user.
---

# Connect the work VPN

Use the available native computer-use tools for Surfshark and Appgate SDP. For the Codex computer-use runtime, select each native app by name with cua.getApp and follow the returned documentation. If native control is unavailable, the screen is locked, or access is denied, report the blocker.

A check request is read-only. Report the visible status of each app and leave connections and authentication alone. For an explicit reconnect request, disconnect the named app first. If Appgate offers only Sign out, tell the user that reconnecting it will require authentication before proceeding. Recheck Appgate after reconnecting Surfshark. For an ordinary connect request, keep existing connections that meet the requirements.

1. Open Surfshark and inspect its status. Select Kazakhstan if needed. Confirm the UI shows both Connected and Kazakhstan before starting or resuming Appgate sign-in. If it does not connect after a bounded wait, report its actual state and leave Appgate sign-in untouched.
2. Open Appgate SDP. If its UI already confirms a connection, report it. Otherwise start sign-in when the user can take over promptly. If the user is remote and cannot interact with this Mac, pause before opening a time-limited OTP prompt.
3. At a password, OTP, identity-provider, or system-permission prompt, stop interacting and give the user control. Use the documented takeover mechanism if the active surface supports it. Ask the user to complete the prompt and tell you when control is back. Keep credentials and codes with the user. Take no screenshots or other UI reads while the user is entering them.
4. After the user returns control, confirm the visible Appgate connection status. If the prompt expired, was rejected, or repeats, report the state and let the user decide whether to retry.

Report one line per app. Include the Surfshark location when visible and identify any step still waiting for the user.
