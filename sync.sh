#!/bin/sh
# Install ExAsm vim files into the user vim runtime.
# Unix (incl. Git Bash/WSL/macOS) defaults to ~/.vim.
# Override the target with VIMDIR (e.g. VIMDIR=$HOME/vimfiles for Windows vim).

DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
vimdir="${VIMDIR:-$HOME/.vim}"

mkdir -p "$vimdir/syntax" "$vimdir/after/syntax" "$vimdir/ftdetect"
cp -f "$DIR/syntax/"*        "$vimdir/syntax/"
cp -f "$DIR/after/syntax/"*  "$vimdir/after/syntax/"
cp -f "$DIR/ftdetect/"*      "$vimdir/ftdetect/"
echo "Installed ExAsm vim files to $vimdir"
