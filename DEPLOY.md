# Deployment Guide

## Deploy to GitHub

### Option 1: Create New GitHub Repository

1. **Create repository on GitHub**:
   - Go to https://github.com/new
   - Repository name: `multi-agents` (or your choice)
   - Description: "Experimental multi-agent orchestrator for Claude Code - compare Opus/Sonnet/Haiku in parallel"
   - Public or Private (your choice)
   - **Do NOT** initialize with README (we already have one)
   - Click "Create repository"

2. **Push to GitHub**:
```bash
cd /Volumes/code/personal/github/multi-agents

# Add remote (replace YOUR-USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR-USERNAME/multi-agents.git

# Push
git push -u origin main
```

### Option 2: Push to Existing Repository

If you already created the repo:

```bash
cd /Volumes/code/personal/github/multi-agents

# Add remote (replace YOUR-USERNAME)
git remote add origin https://github.com/YOUR-USERNAME/multi-agents.git

# Push
git push -u origin main
```

## Install as Claude Code Plugin

### From Local Directory

```bash
# Copy to Claude Code plugins directory
cp -r /Volumes/code/personal/github/multi-agents ~/.claude/plugins/multi-agent-orchestrator@local
```

### From GitHub (after pushing)

```bash
# Clone from your GitHub
cd ~/.claude/plugins
git clone https://github.com/YOUR-USERNAME/multi-agents.git multi-agent-orchestrator@github
```

## Enable Plugin

1. **Edit Claude Code settings**:
```bash
# Edit settings file
code ~/.claude/settings.json
```

2. **Add plugin**:
```json
{
  "enabledPlugins": {
    "multi-agent-orchestrator@local": true
  }
}
```

Or if installed from GitHub:
```json
{
  "enabledPlugins": {
    "multi-agent-orchestrator@github": true
  }
}
```

3. **Restart Claude Code** or reload configuration

## Verify Installation

1. Open Claude Code
2. Try: `"Run all three planning agents on: Design a simple feature"`
3. Should execute planner-opus, planner-sonnet, planner-haiku in parallel
4. Should show comparison of outputs

## Troubleshooting

**Plugin not showing up**:
- Check settings.json syntax is valid
- Verify plugin directory path is correct
- Restart Claude Code

**Agents not executing**:
- Check agent files exist in agents/ directory
- Verify plugin.json is valid JSON
- Check Claude Code logs for errors

**GitHub push fails**:
- Verify remote URL is correct
- Check GitHub authentication (may need personal access token)
- Ensure repository exists on GitHub

## Next Steps

1. Run first experiment (see experiments/README.md)
2. Compare model outputs
3. Track learnings about which models excel at what
4. Share interesting findings!

## Update Plugin

After making changes:

```bash
cd /Volumes/code/personal/github/multi-agents

# Commit changes
git add -A
git commit -m "Your changes description"

# Push to GitHub
git push

# If installed from GitHub, pull updates
cd ~/.claude/plugins/multi-agent-orchestrator@github
git pull

# If installed from local, copy updated files
cp -r /Volumes/code/personal/github/multi-agents ~/.claude/plugins/multi-agent-orchestrator@local
```

## Share Your Plugin

If you want others to use it:

1. Make repository public on GitHub
2. Add good README and examples
3. Share repository URL
4. Others can install via:
   ```bash
   cd ~/.claude/plugins
   git clone https://github.com/YOUR-USERNAME/multi-agents.git
   ```

## Contributing

Found a bug or want to improve?

1. Fork the repository
2. Create feature branch
3. Make changes
4. Test thoroughly
5. Submit pull request

---

**Quick Deploy**:
```bash
# 1. Create repo on GitHub (https://github.com/new)
# 2. Run these commands:
cd /Volumes/code/personal/github/multi-agents
git remote add origin https://github.com/YOUR-USERNAME/multi-agents.git
git push -u origin main
```

Done!
