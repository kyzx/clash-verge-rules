# Shared routing rules

Edit rules/source.json in order. Only public domains reviewed for disclosure belong here. One contiguous proxy block precedes the direct fallback. Platform files are empty by design. New policy types or platform differences require extending the generator and tests first.

Run `python3 -B scripts/build.py`, review the full diff and update tests/reviewed.sha256 from the approved list. Run `python3 -B scripts/validate.py`. Test candidate locally, require successful CI and promote the exact checked commit to stable. Clients follow stable. Restore previous contents with a new commit for rollback.

Use both Clash templates with LOCAL_GROUP replaced locally. Merge existing providers. Shadowrocket uses configuration routing and the provided Rule fragment. Its explicit download host already matches the shared list. Refresh remote lists separately from node subscriptions. Never commit device configuration.
