---
title: Account API Reference
---

# Account API Reference

- POST /api/auth/verify — send email verification code (body: {email}).
- GET /api/auth/verify?code=CODE — verify email code.
- GET /api/account/settings — get email, verification status, coins, bucks.
- POST /api/account/settings — change password or email (body: {password, new_password, email}).
- DELETE /api/account/delete — delete account (body: {password, reason}).
