# Cost and Cleanup

Local labs: no cost and no cloud resources. Delete `workspace/` when finished.

Optional live probes (Labs 5.1, 6.1, 12.1, 16.1): calls are billed per token on the channel you choose. Prices change; check current pricing and set a spend limit on a sandbox account. After the probe:
1. Revoke or rotate the key or role you used.
2. Confirm in the channel's usage view that consumption has stopped.
3. Delete `workspace/live-probe-*` if the output is no longer needed.
