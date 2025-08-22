The update process will follow a standrad version control workflow.
- Prompt and config changes will be made on a feature branch with parent branch from "main". Each branch correlates to each change to isolate any future issues.
- Commit comments will document changes reason for change and any related issues observed from prior testing resulting in the change
- Pull request when change is ready for review, to allow for a reviewer and possibly an approver who is more experienced/ similarly experienced in prompt engineering, safety and compliance to check through changed.

We will then enter testing at this time, following:
- Run pull request on every single approved pull request based on golden rule's automation-concept.py.
- Generate a report summarising pass and fail. For human review of any changes to metrics defined in testing framework.
- Accept or reject pull request based on desired threshold set by respective stakeholders, to determine which branches can be merged.

Then, go through approval process:
- Review, test results of changes, making sure everything is as intended based on metrics.
- Abtain approval from stakeholders/ a senior member of the team.
- Merge if all is approved and update document version number

Deployment:
- Simulated environemnt, deploy in a simulated environment, running tests using anonymised prompts.
- Monitor response, checking for expected behavior
- Prod release, if all previous stages are successful, push to production. Document date, version, changes for version control

Potential rollback:
In the case where what was deployed is problematic,
- Identify issues based on user feedback and behavior
- Revert to prior version in version control
- conduct root cause analysis and document the issue to avoid in the future.


Developer proposes change
      │
      ▼
Create feature branch → Commit changes → Open PR
      │                         │
      ▼                         │
Run tests                       │
      │                         │
      ▼                         ▼
Reviewer approval <─────────────┘
      │
      ▼
Merge to main → Tag version → Deploy to simulated env
      │
      ▼
Tests & monitoring
      │
      ▼
Push to production
      │
      ▼
Monitor & collect feedback
      │
      ├─► Issues? —► Rollback and post‑mortem
      │
      └─► No issues —► Continue iterative improvement


Other possible consideration:
Legal/Moderation/UserConsideration