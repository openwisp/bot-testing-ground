# Ambiguous AI review verdicts

Saved model replies for testing
[openwisp-actions#51](https://github.com/openwisp/openwisp-actions/issues/51)
on GitHub. A real model cannot produce these replies on demand.

- `conflicting-verdicts.txt`: an early review reports a serious finding, then a
  later one says "No issues found".
- `malformed-final.txt`: an early draft says "No issues found", then the final
  review cannot be read.

`ACTIVE` names the reply to use. A test-only change in the
`test/51-before` and `test/51-after` branches of `openwisp-actions` makes
`/security-review` read that reply instead of running the model.
