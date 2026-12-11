[[ $- != *i* ]] && return
command_not_found_handle() {
	stty -echo
	printf "Bad command or file name\n"
	stty echo
}
exit() {
	command_not_found_handle
}
logout() {
	command_not_found_handle
}
shutdown() {
	command_not_found_handle
}
poweroff() {
	command_not_found_handle
}
reboot() {
	command_not_found_handle
}
export IGNOREEOF=1000
stty eof ''
alias grep='grep --color=auto'
prompt_print() {
	if [[ "$PWD" == / ]]; then
		printf "A:"
	else
		printf "A:%s" "$PWD" | tr "[:lower:]" "[:upper:]" | sed 's/\//\\/g'
	fi
}
PS1='A>'
clear
sleep 0.5
export PATH="$PATH:$HOME/.local/bin:$HOME/.cargo/bin"
export EDITOR=/usr/bin/vim
