#!/bin/bash

# Fetch the latest changes and reset to the origin's 17.0-devel branch
sudo git fetch origin 18.0
git reset --hard origin/18.0

# Print update message
echo "Water Vision Technology 18.0 updated..."

# Update Git submodules based on .gitmodules file
git submodule init
git submodule update --remote
echo "Git submodules updated..."
