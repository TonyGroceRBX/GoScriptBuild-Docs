---
title: Signup & CAPTCHA Troubleshooting
---

# Signup & CAPTCHA Troubleshooting

Creating an account on goscriptbuild.com requires Turnstile CAPTCHA verification. If signup fails, here are the most common causes and fixes.

## 'CAPTCHA widget not ready yet'

- The Turnstile script from Cloudflare is still loading. Wait a moment and click Sign up again.
- An adblocker or network filter may be blocking challenges.cloudflare.com. Disable it for this site and refresh.
- If you keep seeing this, try a different browser or incognito window.

## 'Invalid Turnstile verification' / 'Turnstile verification required'

- Complete the CAPTCHA challenge (usually automatic/invisible) before clicking Sign up.
- Refresh the page to get a fresh CAPTCHA token, then try again.
- Tokens expire; do not wait too long after the widget loads before submitting.

## 18+ and Terms acceptance

- You must check “I am 18 years old or older” and “I have read and agree to the Rules & Terms” before signing up.
- Rules & Terms is one page at /rules. It contains the Community Rules and the Terms of Service, and you accept both once.
- Go.Script.Build() is an 18+ platform. Accounts are personal and non-transferable.

## Still stuck?

- Clear your browser cookies/site data for goscriptbuild.com and try again.
- Make sure third-party cookies are not blocked for the site.
- Contact support via the Discord link in Account Security.
