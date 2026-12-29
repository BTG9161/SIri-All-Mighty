#!/bin/sh 
echo "This command makes system-wide shortcut (sym link) of restore_ses, only enter your pass if you agree."
chmod +x restore_ses
sudo ln -sf "$(pwd)/restore_ses" /usr/local/bin/restore_ses
mkdir -p .config
touch .config/SOUL.md .config/USER.md