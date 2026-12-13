# python_hardcore

# . SSH Key Pair

# SSH is ideal if you want passwordless authentication tied directly to your machine without managing expiring tokens.
# Generate a key pair. Open your terminal and run ssh-keygen -t ed25519 -C "your_email@example.com". Press Enter to accept the default file location.
# Start the SSH agent. Run eval "$(ssh-agent -s)" followed by ssh-add ~/.ssh/id_ed25519 to load your key.
# Copy your public key. Display and copy the contents of your public key file by running cat ~/.ssh/id_ed25519.pub.
# Add the key to GitHub. Go to Settings > SSH and GPG keys on GitHub, click New SSH key, paste your key, and save it.
# Use SSH URLs. Clone repositories using the git@github.com:username/repo.git format (or switch existing repositories using git remote set-url origin #   
<ssh-url>).
