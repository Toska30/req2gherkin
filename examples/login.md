# User login

The user should be able to log in with email and password. After three failed
attempts within five minutes, the account should be locked for fifteen minutes.
Locked users should see an error message but not be told that the account is
locked (for security reasons — the message should be the same as for invalid
credentials).

Sessions last 24 hours of inactivity. Users can log out manually, which
invalidates the session.
