setxkbmap es
export XCURSOR_PATH="$HOME/.local/share/icons:/usr/share/icons"
export XCURSOR_THEME="Chicago95_Standard_Cursors"
export XCURSOR_SIZE=32
tput cnorm
~/.local/bin/dwm-status &
(kitty) &
exec dwm
