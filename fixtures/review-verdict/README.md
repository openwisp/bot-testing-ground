# Ambiguous AI review verdicts

Use these saved model replies to reproduce [openwisp-actions#51](https://github.com/openwisp/openwisp-actions/issues/51) without a live model. From the root of this checkout, run:

```sh
actions=/path/to/openwisp-actions
extractor=.github/actions/bot-ai-review/reusable/extract_findings.py
for reply in fixtures/review-verdict/*.txt; do
    git -C "$actions" show "6480736:$extractor" |
        python3 - "$reply" /dev/null security-review
    python3 "$actions/$extractor" "$reply" /dev/null security-review
done
```

With the fix checked out in `openwisp-actions`, the first command for each reply reports `No issues found` and the second reports `Review not completed`.
