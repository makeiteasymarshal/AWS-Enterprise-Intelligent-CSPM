# Finding triage

1. Confirm finding is ACTIVE and inspect workflow status.
2. Verify account, region, resource ID and owner.
3. Check exception registry, business criticality and maintenance window.
4. Validate the resource directly through AWS APIs.
5. Use risk score only to prioritize; it does not authorize changes.
6. Obtain change approval for disruptive operations.
7. Run dry-run and inspect exact target and API action.
8. Execute only through a reviewed least-privilege workflow.
9. Re-read AWS resource state and verify the finding outcome.
10. Persist approver, actor, timestamps, policy version, before/after state and outcome.
