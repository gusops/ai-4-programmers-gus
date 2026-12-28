# Optional GitLab CI check

The [example job](starter-check.yml) assumes the complete starter is the GitLab project root and runs on a company-approved runner with Python 3.10+ and PyYAML 6 already available. It does not download packages. Adapt paths if the sample lives in a subdirectory.

Review the job before including it from your existing `.gitlab-ci.yml`. Use a stage present in your pipeline and validate with your GitLab instance's CI lint. The sample is intentionally inactive in the parent course project.

```yaml
include:
  - local: '/ci/starter-check.yml'
```

Keep application checks independent. For actual projects, run the repository's existing React checks, Java wrapper tests, worker restart checks and approved dependency scans. If shared interfaces change, include contract tests in every affected pipeline. Keep deployment approvals and credentials outside this job.
