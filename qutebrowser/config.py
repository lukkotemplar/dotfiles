config.load_autoconfig()
c.downloads.location.directory = '~/DownloadedFiles'
# Bottom bar
c.colors.statusbar.normal.bg = "#000000"
c.colors.statusbar.normal.fg = "#00cc00"
c.colors.statusbar.insert.bg = "#000000"
c.colors.statusbar.insert.fg = "#00cc00"
c.colors.statusbar.command.bg = "#000000"
c.colors.statusbar.command.fg = "#00cc00"
c.colors.statusbar.caret.bg = "#000000"
c.colors.statusbar.caret.fg = "#00cc00"
c.colors.statusbar.url.fg = "#00cc00"
c.colors.statusbar.url.success.https.fg = "#00cc00"
c.colors.statusbar.url.error.fg = "#00cc00"
c.colors.statusbar.url.warn.fg = "#00cc00"
# Fonts
c.fonts.default_family = 'Ac437 IBM MDA'
c.fonts.default_size = '30pt'
c.fonts.prompts = '30pt Ac437 IBM MDA'
c.fonts.hints = '15pt Ac437 IBM MDA'
c.fonts.tooltip = '15pt Ac437 IBM MDA'
c.fonts.contextmenu = '15pt Ac437 IBM MDA'
# History and autocompletion
c.colors.completion.category.bg = "#000000"
c.colors.completion.category.border.bottom = "#000000"
c.colors.completion.category.border.top = "#000000"
c.colors.completion.category.fg = "#00cc00"
c.colors.completion.fg = "#00cc00"
c.colors.completion.even.bg = "#000000"
c.colors.completion.odd.bg = "#000000"
c.colors.completion.item.selected.bg = "#00cc00"
c.colors.completion.item.selected.fg = "#000000"
c.colors.completion.item.selected.border.bottom = "#00cc00"
c.colors.completion.item.selected.border.top = "#00cc00"
c.colors.completion.item.selected.match.fg = "#aaaaaa"
c.colors.completion.match.fg = "#aaaaaa"
c.colors.completion.scrollbar.bg = "#000000"
c.colors.completion.scrollbar.fg = "#000000"
# Downloads bar
c.colors.downloads.bar.bg = "#000000"
c.colors.downloads.error.bg = "#000000"
c.colors.downloads.error.fg = "#00cc00"
c.colors.downloads.start.bg = "#000000"
c.colors.downloads.start.fg = "#00cc00"
c.colors.downloads.stop.bg = "#000000"
c.colors.downloads.stop.fg = "#00cc00"
# Prompts
c.colors.prompts.bg = "#000000"
c.colors.prompts.fg = "#00cc00"
c.colors.prompts.border = "#000000"
# Hints
c.colors.hints.bg = "#000000"
c.colors.hints.fg = "#00cc00"
c.colors.hints.match.fg = "#aaaaaa"
c.colors.keyhint.bg = "#000000"
c.colors.keyhint.fg = "#00cc00"
c.colors.keyhint.suffix.fg = "#00cc00"
# Errors
c.colors.messages.error.bg = "#000000"
c.colors.messages.error.fg = "#00cc00"
c.colors.messages.error.border = "#000000"
c.colors.messages.info.bg = "#000000"
c.colors.messages.info.fg = "#00cc00"
c.colors.messages.info.border = "#000000"
c.colors.messages.warning.bg = "#000000"
c.colors.messages.warning.fg = "#00cc00"
c.colors.messages.warning.border = "#000000"
# Tab bar
c.colors.tabs.bar.bg = "#000000"
c.colors.tabs.even.bg = "#000000"
c.colors.tabs.even.fg = "#007700"
c.colors.tabs.odd.bg = "#000000"
c.colors.tabs.odd.fg = "#007700"
c.colors.tabs.selected.even.bg = "#000000"
c.colors.tabs.selected.even.fg = "#00cc00"
c.colors.tabs.selected.odd.bg = "#000000"
c.colors.tabs.selected.odd.fg = "#00cc00"
c.colors.tabs.indicator.error = "#000000"
c.colors.tabs.indicator.start = "#000000"
c.colors.tabs.indicator.stop = "#000000"
c.colors.tabs.pinned.odd.bg = "#000000"
c.colors.tabs.pinned.odd.fg = "#00cc00"
c.colors.tabs.pinned.even.bg = "#000000"
c.colors.tabs.pinned.even.fg = "#00cc00"
c.colors.tabs.pinned.selected.odd.bg = "#00cc00"
c.colors.tabs.pinned.selected.odd.fg = "#000000"
c.colors.tabs.pinned.selected.even.bg = "#00cc00"
c.colors.tabs.pinned.selected.even.fg = "#000000"
# Tooltip
c.colors.tooltip.bg = "#000000"
c.colors.tooltip.fg = "#00cc00"
# ctxt menu
c.colors.contextmenu.disabled.bg = "#000000"
c.colors.contextmenu.disabled.fg = "#007700"
c.colors.contextmenu.menu.bg = "#000000"
c.colors.contextmenu.menu.fg = "#00cc00"
c.colors.contextmenu.selected.bg = "#00cc00"
c.colors.contextmenu.selected.fg = "#000000"
# tabs
c.tabs.favicons.show = "never"
c.tabs.title.format = "TAB {index}"
c.tabs.title.alignment = "center"
c.tabs.tooltips = False
c.tabs.show = "never"
# statusbar widgets
c.statusbar.widgets = ["keypress", "search_match"]
c.statusbar.show = "in-mode"
# Search engines
c.url.searchengines = {
	'DEFAULT':
'https://duckduckgo.com/?q={}',
	'i':
'https://duckduckgo.com/?q={}&iax=images&ia=images',
	'v':
'https://duckduckgo.com/?q={}&iax=videos&ia=videos',
	'n':
'https://duckduckgo.com/?q={}&iax=news&ia=news',
	'm':
'https://duckduckgo.com/?q={}&iax=maps&ia=maps',
}
c.url.start_pages = ['file:///home/lukkotemplar/.config/qutebrowser/start.html']
c.url.default_page = 'file:///home/lukkotemplar/.config/qutebrowser/start.html'
c.content.user_stylesheets = [ '~/.config/qutebrowser/duckduckgo.css', '~/.config/qutebrowser/chatgpt.css']
c.qt.args = ['remote-debugging-port=9222', 'disable-features=OverlayScrollbar']
c.scrolling.bar = "never"
