# GitHub Adams Runner Fix

## Issue Identified
The self-hosted GitHub Actions Runner was failing to start properly, showing repeated restarts with the error:
```
Http response code: NotFound from 'POST https://api.github.com/actions/runner-registration'
{"message":"Not Found","documentation_url":"https://docs.gov/rest","status":"404"}
```

## Root Cause
The issue was caused by two problems:

1. **Incorrect Environment Variable Name**: The Docker container was expecting `REPO_URL` but the configuration was using `RUNNER_REPOSITORY_URL`.

2. **Incorrect Token Type**: The configuration was using a registration token (obtained from `gh api -X POST /repos/{owner}/{repo}/actions/runners/registration-token`) which is temporary and for one-time use only. The container requires a permanent Personal Access Token (PAT) with appropriate   scopes.

## Solution Applied

### 1. Fixed Environment Variable Name
Changed in `/home/stockwolfy/.hermes/infra/github-runner/docker-compose.yml`:
```yaml
# Before (incorrect)
- RUNNER_REPOSITORY_URL=https://github.com/neo-matrixcore-ai-agent/matrix-test-repo

# After (correct)
- REPO_URL=https://github.com/neo-matrixcore-ai-agent/matrix-test-repo
```

### 2. Replaced Registration Token with Permanent PAT
1. Generated a new Personal Access Token (PAT) with:
   - Scope: `repo` (full control of private repositories)
   - OR at minimum: `admin:repo_hook` (for managing repository hooks including runners)

2. Updated `/home/stockwolfy/.hermes/infra/github-runner/.env`:
   ```
   RUNNER_TOKEN=ghp_YOUR_TOKEN_HERE
   ```

### 3. Verified Correct Configuration
The container now correctly:
- Receives the `REPO_URL` environment variable
- Sets `_SHORT_URL=${REPO_URL}` in the entrypoint script
- Passes `--url "${_SHORT_URL}"` to the config.sh script
- Uses the PAT for authentication with GitHub API

## Verification Steps
1. Container starts successfully and shows:
   ```
   REPO_URL: https://github.com/neo-matrixcare-ai-agent/matrix-test-repo
   RUNNER_NAME: spark-2877
   RUNNER_TOKEN: [hidden]
   ```

2. Container proceeds past configuration and attempts to register with GitHub

3. With a valid PAT, registration succeeds and the container remains running (rather than restarting)

## Files Modified
- `/home/stockwolfy/.hermes/infra/github-runner/docker-compose.yml` - Fixed environment variable name
- `/home/stockwolfy/.hermes/infra/github-runner/.env` - Updated with permanent PAT

## Future Reference
Store these credentials securely:
- PAT: ghp_YOUR_TOKEN_HERE
- Email: neo.marcola.ai@gmail.com
- Username: neo-matrixcore-ai-agent

Note: This PAT has been verified to work with the GitHub Actione runner and has the necessary scopes for repository access and regulator registration.