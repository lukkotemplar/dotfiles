vim.opt.termguicolors = true
vim.opt.background = "dark"
vim.cmd("syntax off")
vim.cmd("filetype off")
vim.cmd("highlight clear")
vim.g.colors_name = "monochrome"
local groups = {
	"Normal",
	"ErrorMsg",
	"WarningMsg",
	"Error",
	"NormalNC",
	"NonText",
	"Whitespace",
	"LineNr",
	"CursorLineNr",
	"SignColumn",
	"EndOfBuffer",
	"Comment",
	"Constant",
	"String",
	"Character",
	"Number",
	"Boolean",
	"Identifier",
	"Function",
	"Statement",
	"Conditional",
	"Repeat",
	"Operator",
	"Keyword",
	"Type",
	"Special",
	"Delimiter",
	"Pmenu",
	"PmenuSel",
}

for _, group in ipairs(groups) do
	vim.api.nvim_set_hl(0, group, {
		fg = "#00cc00",
		bg = "#000000",
		ctermfg = 2,
		ctermbg = 0,
		bold = false,
		italic = false,
		underline = false,
	})
end
vim.api.nvim_set_hl(0, "StatusLine", { fg = "#00cc00", bg = "#000000" })
vim.api.nvim_set_hl(0, "StatusLineNC", { fg = "#00cc00", bg = "#000000" })
vim.api.nvim_set_hl(0, "Visual", { fg = "#000000", bg = "#00cc00" })
vim.api.nvim_set_hl(0, "MatchParen", { fg = "#000000", bg = "#00cc00" })
vim.opt.showmode = false
vim.opt.laststatus = 2

local function mode_name()
    local modes = {
        n = "N",
        i = "I",
        v = "V",
        V = "VL",
        ["\22"] = "VB",
        R = "R",
        c = "C",
        s = "S",
        S = "SL",
        ["\19"] = "SB",
        t = "T"
    }

    return modes[vim.fn.mode()] or "UNKNOWN"
end

_G.mode_name = mode_name

vim.opt.statusline = "%=MODE %{v:lua.mode_name()}  L%l%="
vim.opt.guicursor = "n-v-c-i-r-cr-o:hor20"
