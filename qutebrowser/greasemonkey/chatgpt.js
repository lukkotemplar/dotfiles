// ==UserScript==
// @name         ChatGPT custom font
// @match        https://chatgpt.com/*
// @run-at       document-end
// ==/UserScript==

const style = document.createElement("style");

style.textContent = `
    :root {
        --font-ui-family: "Ac437 IBM MDA", monospace !important;
	--text-lg: "30px" !important;
	--text-sm: "20px" !important;
	--text-xs: "20px" !important;
    }
    body {
	font-size: 20pt !important;
    }
    .DilRenderer-tB76Jj.DilResponseRoot-HfQrEh,
    .DilRenderer-tB76Jj.DilResponseRoot-HfQrEh * {
	font-family: "Ac437 IBM MDA" !important;
	font-size: 20pt !important;
    }
    .clipViewport-PoovvM {
	font-size: 20pt !important;
    }
    div[aria-label="Ask ChatGPT"] {
	font-size: 20pt !important;
    }
    .font-sans {
	display: none !important;
    }
    .text-fade-truncate {
	font-family: "Ac437 IBM MDA" !important;
	font-size: 20pt !important;
    }
    .min-w-0, .text-codex-description, .cursor-interaction {
	font-size: 20pt !important;
    }
    .text-size-chat, .text-secondary, .text-default {
	font-size: 20pt !important;
    }
    .text-xs {
	display: none !important;
    }
    img[src="https://cdn.auth0.com/avatars/lt.png"] {
	display: none !important;
    }
`;

document.head.appendChild(style);
