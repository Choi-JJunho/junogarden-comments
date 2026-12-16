# junogarden-comments

Public comments for junogarden.com, powered by GitHub Discussions and giscus.

## Verify a config change

Run `python3 -B -m unittest -v` from this repository. The checks use only the
standard library and do not contact GitHub or read any discussions.

Keep the allowlist at `https://junogarden.com`. [giscus compares exact browser
origins](https://github.com/giscus/giscus/blob/main/ADVANCED-USAGE.md#origins),
so a trailing slash or path will not match. `originsRegex` adds matches; leaving
both lists empty or unset removes the restriction. The allowlist controls which
pages can load the widget, not who can view public discussions on GitHub.

If the blog moves, update `giscus.json` and its test together. After an authorized
rollout, open an article and verify that existing comments load without posting
a test comment.
