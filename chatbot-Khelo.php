<style>
    /* Chatbot Container Styles */
    #chat-icon {
        position: fixed;
        bottom: 30px;
        right: 30px;
       background: linear-gradient(135deg, #152985 0%, #001ead 100%);
        color: white;
        width: 65px;
        height: 65px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 28px;
        cursor: pointer;
        z-index: 9999;
        box-shadow: 0 8px 24px rgba(102, 126, 234, 0.4);
        transition: all 0.3s ease;
    }

    #chat-icon:hover {
        transform: scale(1.1);
        box-shadow: 0 12px 32px rgba(102, 126, 234, 0.6);
    }

    #chat-icon img {
        width: 64px;
       
        
    }

    #chat-box {
        position: fixed;
        bottom: 20px;
        right: 30px;
        width: 380px;
        height: 500px;
        background: #ffffff;
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
        display: none;
        flex-direction: column;
        z-index: 9999;
        overflow: hidden;
        animation: slideIn 0.3s ease-out;
    }

    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }

        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    #chat-box.show {
        display: flex;
    }

    #chat-header {
        background: linear-gradient(135deg, #152985 0%, #001ead 100%);
        color: white;
        padding: 20px;
        font-weight: 600;
        font-size: 18px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
    }

    #chat-header .close-btn {
        cursor: pointer;
        font-size: 24px;
        transition: transform 0.2s;
        width: 30px;
        height: 30px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;
    }

    #chat-header .close-btn:hover {
        transform: rotate(90deg);
        background: rgba(255, 255, 255, 0.2);
    }

    #chat-body {
        flex: 1;
        padding: 20px;
        overflow-y: auto;
        background: #f8f9fa;
        display: flex;
        flex-direction: column;
        gap: 15px;
    }

    #chat-body::-webkit-scrollbar {
        width: 6px;
    }

    #chat-body::-webkit-scrollbar-track {
        background: #f1f1f1;
    }

    #chat-body::-webkit-scrollbar-thumb {
        background: #667eea;
        border-radius: 3px;
    }

    .message {
        display: flex;
        align-items: flex-end;
        gap: 8px;
        animation: messageSlide 0.3s ease-out;
    }

    @keyframes messageSlide {
        from {
            opacity: 0;
            transform: translateY(10px);
        }

        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Wrap content to allow stacking options below bubble */
    .message-content {
        display: flex;
        flex-direction: column;
        gap: 5px;
        max-width: 80%;
    }

    .message.user {
        flex-direction: row-reverse;
    }

    .message.user .message-content {
        align-items: flex-end;
    }

    .message-bubble {
        padding: 12px 16px;
        border-radius: 18px;
        font-size: 14px;
        line-height: 1.5;
        word-wrap: break-word;
        white-space: pre-wrap;
        /* Preserve newlines */
    }

    .message.user .message-bubble {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-bottom-right-radius: 4px;
    }

    .message.bot .message-bubble {
        background: white;
        color: #333;
        border-bottom-left-radius: 4px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }

    /* Message Options (Buttons) */
    .message-options {
        display: flex;
        flex-direction: column;
        gap: 5px;
        margin-top: 5px;
        width: 100%;
    }

    .option-btn {
        background: white;
        border: 1px solid #667eea;
        color: #667eea;
        padding: 8px 12px;
        border-radius: 12px;
        cursor: pointer;
        font-size: 13px;
        transition: all 0.2s;
        text-align: left;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
    }

    .option-btn:hover {
        background: #f0f4ff;
        transform: translateX(2px);
    }

    .typing-indicator {
        display: flex;
        gap: 4px;
        padding: 12px 16px;
        background: white;
        border-radius: 18px;
        width: fit-content;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }

    .typing-indicator span {
        width: 8px;
        height: 8px;
        background: #667eea;
        border-radius: 50%;
        animation: typing 1.4s infinite;
    }

    .typing-indicator span:nth-child(2) {
        animation-delay: 0.2s;
    }

    .typing-indicator span:nth-child(3) {
        animation-delay: 0.4s;
    }

    @keyframes typing {

        0%,
        60%,
        100% {
            transform: translateY(0);
            opacity: 0.7;
        }

        30% {
            transform: translateY(-10px);
            opacity: 1;
        }
    }

    #chat-footer {
        display: flex;
        border-top: 1px solid #e0e0e0;
        background: white;
        padding: 15px;
        gap: 10px;
    }

    #chat-input {
        flex: 1;
        padding: 12px 16px;
        border: 2px solid #e0e0e0;
        border-radius: 25px;
        font-size: 14px;
        outline: none;
        transition: border-color 0.3s;
    }

    #chat-input:focus {
        border-color: #667eea;
    }

    #send-btn {
        padding: 12px 24px;
        background: linear-gradient(135deg, #152985 0%, #001ead 100%);
        color: white;
        border: none;
        border-radius: 25px;
        cursor: pointer;
        font-weight: 600;
        font-size: 14px;
        transition: all 0.3s;
        box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
    }

    #send-btn:hover:not(:disabled) {
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(102, 126, 234, 0.4);
    }

    #send-btn:disabled {
        opacity: 0.6;
        cursor: not-allowed;
    }

    .error-message {
        background: #fee;
        color: #c33;
        padding: 12px 16px;
        border-radius: 18px;
        font-size: 14px;
        text-align: center;
    }

    /* Mobile Responsive */
    @media (max-width: 480px) {
        #chat-box {
            width: calc(100vw - 40px);
            height: calc(100vh - 140px);
            right: 20px;
            bottom: 10px;
        }

        #chat-icon {
            right: 20px;
            bottom: 20px;
        }
    }

    /* Reset Button Style */
    #chat-header .refresh-btn {
        cursor: pointer;
        font-size: 20px;
        transition: transform 0.2s;
        width: 30px;
        height: 30px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 50%;
        margin-right: 5px;
    }

    #chat-header .refresh-btn:hover {
        transform: rotate(180deg);
        background: rgba(255, 255, 255, 0.2);
    }

    /* Language Selector Style */
    #language-selector {
        background: rgba(255, 255, 255, 0.2);
        border: 1px solid rgba(255, 255, 255, 0.4);
        color: white;
        padding: 5px 10px;
        border-radius: 8px;
        font-size: 12px;
        cursor: pointer;
        outline: none;
        margin-right: 10px;
    }

    #language-selector option {
        background: #667eea;
        color: white;
    }

    #language-selector:hover {
        background: rgba(255, 255, 255, 0.3);
    }
</style>

<!-- Chat Icon -->
<div id="chat-icon" onclick="toggleChat()">
    <img src="{{asset('public/frontendpages/images/khelo.png')}}" width="32px">
</div>

<!-- Chat Box -->
<div id="chat-box">
    <div id="chat-header">
        <div style="flex-shrink: 0;">
            <div style="font-size: 16px; font-weight: 600;">Ask Neelamani on KIYG - Telangana</div>
            <div style="font-size: 12px; opacity: 0.9; margin-top: 2px;">We're here to help!</div>
        </div>
        <div style="display: flex; align-items: center; flex-shrink: 0;">
            <span class="refresh-btn" onclick="resetChatSession(event)" title="Reset Chat">🔄</span>
            <span class="close-btn" onclick="toggleChat()" title="Close">✖</span>
        </div>
    </div>

    <div id="chat-body">
    </div>

    <div id="chat-footer">
        <input type="text" id="chat-input" placeholder="Type your message..." onkeypress="handleKeyPress(event)" />
        <button id="send-btn" onclick="sendMessage()">Send</button>
    </div>
</div>

<script>
    // Python FastAPI bot endpoint (local uvicorn: uvicorn api.main:app --port 8000).
    const CHAT_API_URL = 'http://127.0.0.1:8000/chat'; // <-- change the bot API URL here

    // Per-website service menu settings. The same Python bot serves several websites,
    // so each site hides the services it doesn't need and adds its own here.
    // The service menu can come back after "Hi", "Main Menu" or "Switch Bot", so it is
    // recognised by its options rather than by what was sent.
    const CHATBOT_MENU_CONFIG = {
        // Services to hide on this site, by the bot's option value (the same in every language).
        // Service values: bot_cmcup (CM Cup), bot_regular (Regular Trainee), bot_summer (Summer Camp).
        hide: [
            'bot_cmcup',
            'bot_summer',
            'bot_regular',
            'ki_4',        // "Switch Bot" - this page shows only Your Khelo Telangana Sports Mithra
            'switch_bot',
            'rt_sport_*',  // "Regular Trainee - sport" buttons (* = starts with)
        ],
        // Extra services for this site, added to the service menu (the menu that had options hidden).
        // Give `url` to open a link in a new tab, or `query` to send that text to the bot.
        add: [
            
        ]
    };

    function applySiteMenuConfig(options, lang) {
        const isHidden = v => CHATBOT_MENU_CONFIG.hide.some(h => h.endsWith('*') ? v.startsWith(h.slice(0, -1)) : v === h);
        const kept = options.filter(option => !isHidden(String(option.value).toLowerCase()));
        if (kept.length === options.length) {
            return options; // Nothing hidden, so this isn't the service menu
        }
        CHATBOT_MENU_CONFIG.add.forEach(extra => {
            const label = (typeof extra.label === 'string') ? extra.label : (extra.label[lang] || extra.label.en);
            kept.push({ label: label, value: extra.query || label, url: extra.url || null });
        });
        return kept;
    }

    // Language to show button labels in: the tracked language, or detected from the bot's text.
    function getDisplayLanguage(text) {
        let lang = (currentLanguage || 'en').toLowerCase();
        if (lang === 'english') lang = 'en';
        if (lang === 'telugu') lang = 'te';
        if (lang === 'hindi') lang = 'hi';
        if (lang === 'en') {
            if (/[ఀ-౿]/.test(text)) lang = 'te';
            else if (/[ऀ-ॿ]/.test(text)) lang = 'hi';
        }
        return lang;
    }

    // This page opens straight into Your Khelo Telangana Sports Mithra (no bot picker).
    const START_QUERY = 'bot_kheloindia';

    let currentSessionId = null;
    let isChatInitialized = false;
    let currentLanguage = 'en'; // Default language

    // Language selector change handler
    /*document.addEventListener('DOMContentLoaded', function () {
        const langSelector = document.getElementById('language-selector');
        if (langSelector) {
            langSelector.addEventListener('change', function () {
                currentLanguage = this.value;
            });
        }
    });*/
	
	document.addEventListener('DOMContentLoaded', function () {

	const langSelector = document.getElementById('language-selector');

		if (langSelector) {
			langSelector.addEventListener('change', function () {
				currentLanguage = this.value;
			});
		}

		// Automatically open chatbot only on Home page
		const isHomePage = window.location.pathname === '/' ;

		if (isHomePage) {

			const chatBox = document.getElementById('chat-box');

			if (chatBox) {
				chatBox.classList.add('show');

				if (!isChatInitialized) {
					isChatInitialized = true;
					sendMessage(START_QUERY, true);
				}
			}
		}

	});

    function toggleChat() {
        const chatBox = document.getElementById('chat-box');
        chatBox.classList.toggle('show');

        if (chatBox.classList.contains('show')) {
            document.getElementById('chat-input').focus();
            if (!isChatInitialized) {
                isChatInitialized = true;
                sendMessage(START_QUERY, true);
            }
        }
    }

    function resetChatSession(event) {
        if (event) event.stopPropagation();
        currentSessionId = null;
        const chatBody = document.getElementById('chat-body');
        // Clear chat history
        chatBody.innerHTML = '';

        // Clear input
        document.getElementById('chat-input').value = '';

        // Reset controls state
        document.getElementById('send-btn').disabled = false;
        document.getElementById('chat-input').disabled = false;
        document.getElementById('chat-input').focus();

        // Trigger Hi
        isChatInitialized = true;
        sendMessage(START_QUERY, true);
    }

    function handleKeyPress(event) {
        if (event.key === 'Enter') {
            sendMessage();
        }
    }

    function processMessageText(text) {
        const lines = text.split('\n');
        const options = [];
        const cleanLines = [];
        // Regex to match lines starting with a number, followed by optional non-word chars (emojis, dots), then space, then text
        // This handles "1️⃣ Player", "1. Player", "1 Player" etc.
        const regex = /^(\d+)[^\w\s]*\s+(.+)$/;

        lines.forEach(line => {
            const trimmedLine = line.trim();
            const match = trimmedLine.match(regex);
            if (match) {
                options.push({
                    value: match[1], // The number (e.g., "1")
                    label: trimmedLine // Keep the full line as label e.g., "1️⃣ Player Registration..."
                });
            } else {
                cleanLines.push(line);
            }
        });
        let cleanText = cleanLines.join('\n').trim();
        // Remove excessive newlines (more than 2) caused by removing option lines
        cleanText = cleanText.replace(/\n{3,}/g, '\n\n');

        return {
            options: options,
            cleanText: cleanText
        };
    }

    function formatMessage(text) {
        // Escape HTML special characters to prevent XSS
        let formatted = text.replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#039;");

        // Convert #### text to a centered subtitle line (Khelo Telangana welcome: 8th Edition | dates)
        formatted = formatted.replace(/^#### (.*)\n*/gm, '<div style="margin: 0 0 4px; text-align: center; font-size: 14px; font-weight: 600; line-height: 1.3;">$1</div>');

        // Convert ### text to Heading 3
        formatted = formatted.replace(/^### (.*$)/gm, '<h3 style="margin: 5px 0; font-size: 16px; font-weight: 700;">$1</h3>');

        // Convert ## text to Heading 2
        formatted = formatted.replace(/^## (.*$)/gm, '<h2 style="margin: 6px 0; font-size: 17px; font-weight: 700;">$1</h2>');

        // Convert # text to Heading 1 (centered, used for the Khelo Telangana title)
        // Khelo Telangana welcome header: "**🏆 title**" + "**📅 dates**" at the top -> centered, no gap
        formatted = formatted.replace(/^\*\*(🏆[^\n]*?)\*\*\n\*\*(📅[^\n]*?)\*\*[ \t]*\n?/, (m, title, sub) =>
            '<div style="margin: 0; text-align: center; font-size: 18px; font-weight: 700; line-height: 1.3;">' + title + '</div>' +
            '<div style="margin: 0; text-align: center; font-size: 14px; font-weight: 700; line-height: 1.3;">' + sub + '</div>');

        // A **bold** line right after the title is shown centered under it (Khelo Telangana: dates line)
        formatted = formatted.replace(/^# (.*)\n*(?:\*\*(.+?)\*\*[ \t]*\n?)?/gm, (m, title, sub) =>
            '<h1 style="margin: 0; font-size: 18px; font-weight: 700; text-align: center; line-height: 1.3;">' + title + '</h1>' +
            (sub ? '<div style="margin: 0; text-align: center; font-size: 14px; font-weight: 700; line-height: 1.3;">' + sub + '</div>' : ''));

        // Convert **text** to Extra Bold (font-weight: 800)
        formatted = formatted.replace(/\*\*(.*?)\*\*/g, '<strong style="font-weight: 800;">$1</strong>');

        // Convert *text* to Semi Bold (font-weight: 600)
        formatted = formatted.replace(/\*(.*?)\*/g, '<span style="font-weight: 600;">$1</span>');

        // Convert Markdown links [text](url) to clickable links
        formatted = formatted.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" style="color: #667eea; text-decoration: underline; font-weight: 500;">$1</a>');

        // Convert plain URLs (starting with http/https) that aren't already part of a link
        formatted = formatted.replace(/(?<!href="|">)(https?:\/\/[^\s]+)/g, '<a href="$1" target="_blank" style="color: #667eea; text-decoration: underline;">$1</a>');

        return formatted;
    }

    function addMessage(text, isUser = false, explicitOptions = []) {
        const chatBody = document.getElementById('chat-body');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${isUser ? 'user' : 'bot'}`;

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';

        let displayText = text;
        let options = explicitOptions;

        if (!isUser && options.length === 0) {
            const processed = processMessageText(text);
            displayText = processed.cleanText;
            options = processed.options;
        }

        if (!isUser) {
            options = applySiteMenuConfig(options, getDisplayLanguage(text));
        }

        const bubbleDiv = document.createElement('div');
        bubbleDiv.className = 'message-bubble';
        // Use innerHTML to render links, but ensure text is properly escaped in formatMessage
        bubbleDiv.innerHTML = formatMessage(displayText);
        contentDiv.appendChild(bubbleDiv);

        if (!isUser) {

            const optionsDiv = document.createElement('div');
            optionsDiv.className = 'message-options';
            let hasButtons = false;

            if (options.length > 0) {
                options.forEach(option => {
                    const btn = document.createElement('button');
                    btn.className = 'option-btn';
                    btn.textContent = option.label;
                    btn.onclick = () => {
                        if (option.url) {
                            window.open(option.url, '_blank');
                        } else {
                            sendMessage(option.value, false, option.label);
                        }
                    };
                    optionsDiv.appendChild(btn);
                    hasButtons = true;
                });
            }

            // Add persistent Main Menu button to every bot message, EXCEPT the welcome message
            const isWelcomeMessage = text.includes("Welcome to Telangana Sports Authority");

            if (!isWelcomeMessage) {
                // Determine language for the button
                let btnLang = currentLanguage;

                // Fallback detection if currentLanguage is 'en' but text contains Telugu or Hindi
                if (btnLang === 'en') {
                    if (/[\u0C00-\u0C7F]/.test(text)) btnLang = 'te';
                    else if (/[\u0900-\u097F]/.test(text)) btnLang = 'hi';
                }

                const translations = {
                    'en': 'Main Menu',
                    'english': 'Main Menu',
                    'hi': 'मुख्य मेनू',
                    'hindi': 'मुख्य मेनू',
                    'te': 'ప్రధాన మెనూ',
                    'telugu': 'ప్రధాన మెనూ'
                };
                const mainMenuText = translations[btnLang.toLowerCase()] || 'Main Menu';

                const resetBtn = document.createElement('button');
                resetBtn.className = 'option-btn';
                resetBtn.innerHTML = mainMenuText;
                resetBtn.style.color = '#d9534f';
                resetBtn.style.borderColor = '#d9534f';
                resetBtn.onclick = () => sendMainMenuMessage();
                optionsDiv.appendChild(resetBtn);
                hasButtons = true;
            }

            contentDiv.appendChild(optionsDiv);
        }

        messageDiv.appendChild(contentDiv);
        chatBody.appendChild(messageDiv);

        // Auto scroll to bottom
        chatBody.scrollTop = chatBody.scrollHeight;
    }

    function showTypingIndicator() {
        const chatBody = document.getElementById('chat-body');
        const typingDiv = document.createElement('div');
        typingDiv.className = 'message bot';
        typingDiv.id = 'typing-indicator';

        const indicator = document.createElement('div');
        indicator.className = 'typing-indicator';
        indicator.innerHTML = '<span></span><span></span><span></span>';

        typingDiv.appendChild(indicator);
        chatBody.appendChild(typingDiv);
        chatBody.scrollTop = chatBody.scrollHeight;
    }

    function hideTypingIndicator() {
        const indicator = document.getElementById('typing-indicator');
        if (indicator) {
            indicator.remove();
        }
    }

    function showError(message) {
        const chatBody = document.getElementById('chat-body');
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        errorDiv.textContent = message;
        chatBody.appendChild(errorDiv);
        chatBody.scrollTop = chatBody.scrollHeight;
    }

    // Separate function for Main Menu - preserves current language
    async function sendMainMenuMessage() {
        console.log('========== MAIN MENU CLICKED ==========');
        console.log('Step 1: Current language BEFORE Main Menu:', currentLanguage);

        const input = document.getElementById('chat-input');
        const sendBtn = document.getElementById('send-btn');

        // Reset session for Main Menu
        currentSessionId = null;

        // Store the current language before the API call
        const preservedLanguage = currentLanguage;
        console.log('Step 2: Language preserved as:', preservedLanguage);

        // Disable input while processing
        sendBtn.disabled = true;
        input.disabled = true;

        // Show typing indicator
        showTypingIndicator();

        try {
            const payload = {
                query: START_QUERY,
                language: preservedLanguage // Use preserved language
            };

            console.log('Step 3: Sending payload to API:', JSON.stringify(payload));

            //const response = await fetch('chat.php', {
				const response = await fetch(CHAT_API_URL, {
                method: 'POST',
                headers: {
                    'Accept': 'application/json',
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });
            hideTypingIndicator();

            if (!response.ok) {
                throw new Error('Failed to get response from server');
            }

            const data = await response.json();
            console.log('Step 4: Bot response received:', data);
            console.log('Step 4a: Bot returned language:', data.language);

            // Track session_id from response
            if (data.session_id) {
                currentSessionId = data.session_id;
            }

            // DO NOT update language from bot response for Main Menu
            // Keep the preserved language
            currentLanguage = preservedLanguage;
            console.log('Step 5: Language AFTER Main Menu (preserved):', currentLanguage);
            console.log('========== MAIN MENU COMPLETE ==========');

            // Handle the response
            if (data.text) {
                let options = [];
                if (data.menus && Array.isArray(data.menus)) {
                    options = data.menus.map(menu => ({
                        label: menu.name,
                        value: menu.value
                    }));
                }
                addMessage(data.text, false, options);
            } else if (data.response || data.answer || data.reply) {
                const botReply = data.response || data.answer || data.reply;
                addMessage(botReply, false);
            } else if (typeof data === 'string') {
                addMessage(data, false);
            } else {
                showError('Sorry, I couldn\'t process that request.');
            }

        } catch (error) {
            hideTypingIndicator();
            console.error('Main Menu error:', error);
            showError('Sorry, something went wrong. Please try again later.');
        } finally {
            // Re-enable input
            sendBtn.disabled = false;
            input.disabled = false;
            input.focus();
        }
    }

    async function sendMessage(text = null, silent = false, explicitParams = null) {
        const input = document.getElementById('chat-input');
        const sendBtn = document.getElementById('send-btn');

        // Determine the text to send (query) and the text to display (label)
        // explicitParams can be a string (displayLabel) for backward compatibility or better naming
        const displayLabel = (typeof explicitParams === 'string') ? explicitParams : null;

        let message = text !== null ? text : input.value.trim();
        if (['hi', 'hello', 'menu', 'main menu'].includes(message.toLowerCase())) {
            message = START_QUERY; // never show the bot picker on this page
        }
        const displayMessage = displayLabel || (text === null ? input.value.trim() : message);

        if (!message) return;

        // Add user message to chat UI
        if (!silent) {
            addMessage(displayMessage, true);
        }

        // Clear input if we used it
        if (text === null) {
            input.value = '';
        }

        // Disable input while processing
        sendBtn.disabled = true;
        input.disabled = true;

        // Show typing indicator
        showTypingIndicator();

        try {
            // Reset session if user types "Hi" (case-insensitive)
            if (message === START_QUERY) {
                currentSessionId = null;
            }

            // Use the current active language (tracked from bot responses, default: 'en')
            const payload = {
                query: message,
                language: currentLanguage // Options: 'en', 'hi', 'te' - updated from bot response
            };
            if (currentSessionId) {
                payload.session_id = currentSessionId;
            }

            console.log('Sending payload:', payload);
            console.log('Current language being sent:', currentLanguage);

            const response = await fetch(CHAT_API_URL, {
                method: 'POST',
                headers: {
                    'Accept': 'application/json',
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(payload)
            });
            hideTypingIndicator();

            if (!response.ok) {
                throw new Error('Failed to get response from server');
            }

            const data = await response.json();

            // Track session_id from response
            if (data.session_id) {
                currentSessionId = data.session_id;
            }

            // Track language from bot response - but ONLY if this wasn't a Main Menu click
            // This preserves the user's current language when going back to Main Menu
            if (data.language && message.trim().toLowerCase() !== 'hi') {
                currentLanguage = data.language;
                console.log('Language received from bot:', data.language);
                console.log('currentLanguage updated to:', currentLanguage);
            } else if (data.language) {
                console.log('Main Menu click - keeping current language:', currentLanguage, '(bot returned:', data.language + ')');
            }
            // Handle the response - adjust based on your API response structure
            if (data.text) {
                let options = [];
                if (data.menus && Array.isArray(data.menus)) {
                    options = data.menus.map(menu => ({
                        label: menu.name,
                        value: menu.value
                    }));
                }
                addMessage(data.text, false, options);
            } else if (data.response || data.answer || data.reply) {
                const botReply = data.response || data.answer || data.reply;
                addMessage(botReply, false);
            } else if (typeof data === 'string') {
                addMessage(data, false);
            } else {
                showError('Sorry, I couldn\'t process that request.');
            }

        } catch (error) {
            hideTypingIndicator();
            console.error('Chat error:', error);
            showError('Sorry, something went wrong. Please try again later.');
        } finally {
            // Re-enable input
            sendBtn.disabled = false;
            input.disabled = false;
            input.focus();
        }
    }



</script>
