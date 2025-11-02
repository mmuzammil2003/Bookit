# Fixing Git Push Permission Error

## Problem
- Remote: Permission to Hayeef/Bookit.git denied to mmuzammi12003
- Error 403: The requested URL returned error

## Solutions

### Option 1: Use Personal Access Token (Recommended)

1. **Create a GitHub Personal Access Token:**
   - Go to GitHub.com → Settings → Developer settings → Personal access tokens → Tokens (classic)
   - Click "Generate new token (classic)"
   - Give it a name (e.g., "Bookit Project")
   - Select scopes: `repo` (full control of private repositories)
   - Click "Generate token"
   - **COPY THE TOKEN IMMEDIATELY** (you won't see it again)

2. **Push using the token:**
   ```powershell
   git push https://YOUR_TOKEN@github.com/Hayeef/Bookit.git main
   ```
   Or update the remote URL:
   ```powershell
   git remote set-url origin https://YOUR_TOKEN@github.com/Hayeef/Bookit.git
   git push
   ```

### Option 2: Change Remote to Your Own Repository

If you want to push to YOUR OWN repository:

1. **Create a new repository on GitHub** (if you don't have one)
   - Go to github.com
   - Click "+" → New repository
   - Name it "Bookit"

2. **Update the remote URL:**
   ```powershell
   git remote set-url origin https://github.com/mmuzammi12003/Bookit.git
   git push -u origin main
   ```

### Option 3: Switch to SSH (If you have SSH keys set up)

1. **Update remote to use SSH:**
   ```powershell
   git remote set-url origin git@github.com:Hayeef/Bookit.git
   git push
   ```

### Option 4: Get Added as Collaborator

If "Hayeef" should give you access:
- Ask the repository owner (Hayeef) to add you as a collaborator
- Go to repository Settings → Collaborators → Add collaborator
- Enter your GitHub username: mmuzammi12003

## Quick Fix (If you own the repository):

If you are "Hayeef" or have access, use a Personal Access Token:

```powershell
# Option A: Use token in URL
git remote set-url origin https://YOUR_PERSONAL_ACCESS_TOKEN@github.com/Hayeef/Bookit.git
git push

# Option B: Push with token directly
git push https://YOUR_PERSONAL_ACCESS_TOKEN@github.com/Hayeef/Bookit.git main
```

## Notes:
- GitHub no longer accepts passwords for authentication
- You MUST use Personal Access Tokens or SSH keys
- Make sure you have write access to the repository

