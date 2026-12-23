#!/usr/bin/env bash

cd "$(dirname "${BASH_SOURCE}")";

function doIt() {
    mkdir -p ~/.codex ~/.claude ~/.config/nvim ~/.config/tmux \
        ~/Library/Application\ Support/Cursor/User \
        ~/Library/Application\ Support/Sublime\ Text/Packages/User;
    rsync --exclude ".git/" \
        --exclude ".DS_Store" \
        --exclude ".macos" \
        --exclude "bootstrap.sh" \
        --exclude "README.md" \
        --exclude "git" \
        --exclude "iterm2" \
        --exclude "karabiner" \
        --exclude "sublime" \
        --exclude "cursor" \
        --exclude "ai" \
        --exclude ".claude/skills" \
        --exclude ".codex/skills" \
        --exclude "brew*" \
        --exclude ".hammerspoon" \
        --exclude "settings.sublime-*" \
        -avh --no-perms . ~;
    rsync -avh --no-perms \
        cursor/settings.json \
        ~/Library/Application\ Support/Cursor/User/settings.json;
    rsync -avh --no-perms \
        sublime/Preferences.sublime-settings \
        ~/Library/Application\ Support/Sublime\ Text/Packages/User/Preferences.sublime-settings;
    ./bin/ai-sync --home;
    source ~/.bash_profile;
}

if [ "$1" == "--force" -o "$1" == "-f" ]; then
    doIt;
else
    read -p "This may overwrite existing files in your home directory. Are you sure? (y/n) " -n 1;
    echo "";
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        doIt;
    fi;
fi;

unset doIt;
