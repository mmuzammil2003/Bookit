# How to Push to GitHub Repository

## Step 1: Create a Personal Access Token

1. Go to: https://github.com/settings/tokens
2. Click **"Generate new token"** → **"Generate new token (classic)"**
3. Give it a name: `Bookit Project Token`
4. Select expiration (90 days recommended)
5. **Check the `repo` scope** (full control of private repositories)
6. Click **"Generate token"**
7. **COPY THE TOKEN** - you won't see it again!

## Step 2: Push Using the Token

You have two options:

### Option A: Update Remote URL with Token (One-time setup)

```powershell
git remote set-url origin https://YOUR_TOKEN@github.com/Hayeef/Bookit.git
git push
```

Replace `YOUR_TOKEN` with your actual token.

### Option B: Push with Token in Command (Temporary)

```powershell
git push https://YOUR_TOKEN@github.com/Hayeef/Bookit.git main
```

### Option C: Use GitHub CLI (Recommended for ease)

1. Install GitHub CLI if not installed
2. Run: `gh auth login`
3. Then: `git push`

## Important Notes:
- Never commit your token to git!
- Tokens act as your password - keep them secret
- If you share the repository, use SSH keys or add collaborators instead

