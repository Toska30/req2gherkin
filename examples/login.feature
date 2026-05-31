Feature: User login with brute-force protection

  Scenario: Successful login with valid credentials
    Given a user has registered with email "user@example.com" and password "ValidPass123"
    When the user submits valid credentials
    Then the user is logged in
    And a session is created
    And the session expires after 24 hours of inactivity

  Scenario: Failed login with invalid password
    Given a user has registered with email "user@example.com"
    When the user submits the email with an incorrect password
    Then the login is rejected
    And the user sees a generic "invalid credentials" error message

  Scenario: Account locks after three failed attempts within five minutes
    Given a user has registered with email "user@example.com"
    And the user has failed two login attempts in the past five minutes
    When the user submits incorrect credentials again
    Then the login is rejected
    And the account is locked for fifteen minutes

  Scenario: Locked account shows generic error, not "locked" message
    Given an account is currently locked
    When the user submits valid credentials
    Then the login is rejected
    And the user sees the same "invalid credentials" error as for wrong password
    # QUESTION: should valid-credential login during lockout count toward another lockout window?

  Scenario: Lockout expires after fifteen minutes
    Given an account was locked at T+0
    And fifteen minutes have passed
    When the user submits valid credentials
    Then the user is logged in

  Scenario: Manual logout invalidates the session
    Given a user is logged in
    When the user clicks "Log out"
    Then the session is invalidated
    And subsequent requests with the session token are rejected
