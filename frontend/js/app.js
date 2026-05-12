(function () {
    'use strict';

    const state = {
        userId: localStorage.getItem('mindcare_uid') || crypto.randomUUID(),
        conversations: [],
        activeConvId: null,
        isTyping: false,
        selectedFile: null,
        selectedFileDataUrl: null,
        user: null,
        tier: 'anonymous',
        remaining: 5,
        limit: 5
    };
    localStorage.setItem('mindcare_uid', state.userId);

    const MOOD_COLORS = {
        happy:'#fcd34d', calm:'#67e8f9', grateful:'#6ee7b7', hopeful:'#a78bfa',
        neutral:'#94a3b8', worried:'#fdba74', anxious:'#fb923c', sad:'#60a5fa',
        lonely:'#818cf8', angry:'#f87171', stressed:'#fbbf24', overwhelmed:'#e879f9',
        depressed:'#475569', crisis:'#ef4444'
    };

    const hdrs = () => ({ 'Content-Type':'application/json', 'x-user-id': state.userId });
    const $ = id => document.getElementById(id);
    let els = {};

    function init() {
        els = {
            sidebar:$('sidebar'), sidebarOverlay:$('sidebarOverlay'), sidebarToggle:$('sidebarToggle'),
            convList:$('conversationList'), newChatBtn:$('newChatBtn'),
            messagesArea:$('messagesArea'), welcomeScreen:$('welcomeScreen'),
            chatTitle:$('chatTitle'), moodRing:$('moodRing'), moodLabel:$('moodLabel'),
            deleteChatBtn:$('deleteChatBtn'), globalMoodDot:$('globalMoodDot'),
            globalMoodText:$('globalMoodText'),
            messageInput:$('messageInput'), sendBtn:$('sendBtn'),
            attachBtn:$('attachBtn'), fileInput:$('fileInput'),
            filePreview:$('filePreview'), fileName:$('fileName'),
            fileIcon:$('fileIcon'), fileRemoveBtn:$('fileRemoveBtn'),
            userSection:$('userSection'), userName:$('userName'),
            loginBtn:$('headerLoginBtn'), logoutBtn:$('headerLogoutBtn'),
            limitBar:$('limitBar'), limitText:$('limitText'), limitFill:$('limitFill')
        };

        els.newChatBtn.onclick = createNewChat;
        els.sendBtn.onclick = sendMessage;
        els.messageInput.addEventListener('keydown', e => { if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();sendMessage();} });
        els.messageInput.addEventListener('input', function(){this.style.height='auto';this.style.height=Math.min(this.scrollHeight,140)+'px';});
        els.attachBtn.onclick = () => els.fileInput.click();
        els.fileInput.onchange = handleFileSelect;
        els.fileRemoveBtn.onclick = clearFile;
        els.deleteChatBtn.onclick = deleteActiveChat;
        els.sidebarToggle.onclick = toggleSidebar;
        els.sidebarOverlay.onclick = toggleSidebar;
        if(els.logoutBtn) els.logoutBtn.onclick = logout;

        document.querySelectorAll('.welcome-chip').forEach(chip => {
            chip.onclick = () => {
                const msg = chip.getAttribute('data-msg');
                if(!state.activeConvId){
                    createNewChat().then(()=>{els.messageInput.value=msg;sendMessage();});
                } else { els.messageInput.value=msg;sendMessage(); }
            };
        });

        checkAuth();
    }

    async function checkAuth() {
        try {
            const res = await fetch('/api/auth/me');
            const data = await res.json();
            if(data.loggedIn) {
                state.user = data.user;
                state.userId = data.user.id;
                if(els.userName) els.userName.textContent = data.user.displayName || data.user.email;
                if(els.loginBtn) els.loginBtn.style.display = 'none';
                if(els.logoutBtn) els.logoutBtn.style.display = 'flex';
            } else {
                if(els.userName) els.userName.textContent = 'Guest';
                if(els.loginBtn) els.loginBtn.style.display = 'flex';
                if(els.logoutBtn) els.logoutBtn.style.display = 'none';
            }
        } catch(e) {}
        await fetchStatus();
        loadConversations();
    }

    async function fetchStatus() {
        try {
            const res = await fetch('/api/chat-status', { headers: hdrs() });
            const data = await res.json();
            state.tier = data.tier; state.remaining = data.remaining; state.limit = data.limit;
            updateLimitBar();
        } catch(e) {}
    }

    function updateLimitBar() {
        if(!els.limitText || !els.limitFill) return;
        const pct = Math.max(0, (state.remaining / state.limit) * 100);
        els.limitFill.style.width = pct + '%';
        els.limitText.textContent = `${state.remaining}/${state.limit} messages (${state.tier})`;
        if(state.remaining <= 0) {
            els.messageInput.disabled = true;
            els.messageInput.placeholder = 'Daily limit reached';
            els.sendBtn.disabled = true;
        } else {
            els.messageInput.disabled = false;
            els.messageInput.placeholder = "Share what's on your mind...";
            els.sendBtn.disabled = false;
        }
    }

    async function logout() {
        await fetch('/api/auth/logout', {method:'POST'});
        window.location.href = '/login.html';
    }

    // ========== SIDEBAR ==========
    function toggleSidebar() {
        els.sidebar.classList.toggle('open');
        els.sidebarOverlay.classList.toggle('visible');
    }

    async function loadConversations() {
        try {
            const res = await fetch('/api/conversations', { headers: hdrs() });
            const data = await res.json();
            state.conversations = data.conversations || [];
            renderConversationList();
        } catch(e) {}
    }

    function renderConversationList() {
        els.convList.innerHTML = '';
        if(!state.conversations.length) {
            els.convList.innerHTML = '<div style="padding:20px;text-align:center;color:var(--text-muted);font-size:.8rem;">No conversations yet.<br>Start a new chat! 💜</div>';
            return;
        }
        state.conversations.forEach(conv => {
            const item = document.createElement('div');
            item.className = 'conv-item' + (conv._id === state.activeConvId ? ' active' : '');
            const mc = MOOD_COLORS[conv.lastMood] || MOOD_COLORS.neutral;
            item.innerHTML = `<div class="conv-mood-dot" style="background:${mc};box-shadow:0 0 6px ${mc}"></div>
                <div class="conv-title">${esc(conv.title)}</div>
                <button class="conv-delete" title="Delete"><i class="fas fa-trash-alt"></i></button>`;
            item.onclick = e => { if(e.target.closest('.conv-delete'))return; switchChat(conv._id); if(window.innerWidth<=768)toggleSidebar(); };
            item.querySelector('.conv-delete').onclick = e => { e.stopPropagation(); deleteChat(conv._id); };
            els.convList.appendChild(item);
        });
    }

    async function createNewChat() {
        try {
            const res = await fetch('/api/conversations', {method:'POST', headers:hdrs()});
            const data = await res.json();
            state.conversations.unshift(data.conversation);
            state.activeConvId = data.conversation._id;
            renderConversationList();
            showWelcomeInChat();
            updateHeader('New Conversation','neutral');
            els.deleteChatBtn.style.display='flex';
            els.messageInput.focus();
        } catch(e) {}
    }

    async function switchChat(convId) {
        if(convId===state.activeConvId) return;
        state.activeConvId = convId;
        renderConversationList();
        try {
            const res = await fetch(`/api/conversations/${convId}`, {headers:hdrs()});
            const data = await res.json();
            const conv = data.conversation;
            if(conv.messages && conv.messages.length > 0) {
                showChatView(conv.messages, true);
            } else {
                showWelcomeInChat();
            }
            updateHeader(conv.title, conv.lastMood||'neutral');
            els.deleteChatBtn.style.display='flex';
        } catch(e) {}
    }

    async function deleteChat(convId) {
        try {
            await fetch(`/api/conversations/${convId}`, {method:'DELETE', headers:hdrs()});
            state.conversations = state.conversations.filter(c=>c._id!==convId);
            if(state.activeConvId===convId){
                state.activeConvId=null;
                showMainWelcome();
                updateHeader('MindCare AI','neutral');
                els.deleteChatBtn.style.display='none';
            }
            renderConversationList();
        } catch(e) {}
    }

    function deleteActiveChat() { if(state.activeConvId) deleteChat(state.activeConvId); }

    // ========== CHAT VIEW ==========
    function showMainWelcome() {
        els.messagesArea.innerHTML = '';
        const ws = $('welcomeScreenTpl').content.cloneNode(true);
        els.messagesArea.appendChild(ws);
        els.messagesArea.querySelectorAll('.welcome-chip').forEach(chip => {
            chip.onclick = () => {
                const msg = chip.getAttribute('data-msg');
                createNewChat().then(()=>{els.messageInput.value=msg;sendMessage();});
            };
        });
    }

    function showWelcomeInChat() {
        els.messagesArea.innerHTML = '';
        const ws = $('welcomeScreenTpl').content.cloneNode(true);
        els.messagesArea.appendChild(ws);
        els.messagesArea.querySelectorAll('.welcome-chip').forEach(chip => {
            chip.onclick = () => {
                const msg = chip.getAttribute('data-msg');
                els.messageInput.value = msg;
                sendMessage();
            };
        });
    }

    function showChatView(messages, noAnim) {
        els.messagesArea.innerHTML = '';
        messages.forEach(m => addMsg(m.content, m.role, noAnim));
        scrollBottom();
    }

    function addMsg(content, role, noAnim) {
        const w = document.createElement('div');
        w.className = `message ${role}` + (noAnim ? ' no-anim' : '');
        const av = document.createElement('div'); av.className = 'msg-avatar';
        av.innerHTML = role==='assistant' ? '<i class="fas fa-brain"></i>' : '<i class="fas fa-user"></i>';
        const bb = document.createElement('div'); bb.className = 'msg-bubble';
        bb.innerHTML = fmt(content);
        w.appendChild(av); w.appendChild(bb);
        els.messagesArea.appendChild(w);
    }

    function updateHeader(title, mood) {
        els.chatTitle.textContent = title;
        const c = MOOD_COLORS[mood]||MOOD_COLORS.neutral;
        els.moodRing.style.background=c; els.moodRing.style.boxShadow=`0 0 8px ${c}`;
        els.moodLabel.textContent = mood.charAt(0).toUpperCase()+mood.slice(1);
        els.globalMoodDot.style.background=c; els.globalMoodDot.style.boxShadow=`0 0 8px ${c}`;
        els.globalMoodText.textContent = mood.charAt(0).toUpperCase()+mood.slice(1);
    }

    // ========== SEND ==========
    async function sendMessage() {
        const text = els.messageInput.value.trim();
        const hasFile = state.selectedFile!=null;
        if((!text&&!hasFile)||state.isTyping) return;
        if(!state.activeConvId) await createNewChat();

        // Clear welcome screen if showing
        const wsEl = els.messagesArea.querySelector('.welcome-screen');
        if(wsEl) wsEl.remove();

        let display = text;
        if(hasFile){
            if(state.selectedFile.type.includes('image')){
                display += (text?'\n\n':'')+'!['+state.selectedFile.name+']('+state.selectedFileDataUrl+')';
            } else {
                display += (text?'\n\n':'')+'📎 '+state.selectedFile.name;
            }
        }
        addMsg(display,'user'); scrollBottom();

        const payload = {conversationId:state.activeConvId, message:text||`[Uploaded: ${state.selectedFile.name}]`};
        if(hasFile) payload.file = {name:state.selectedFile.name, type:state.selectedFile.type, dataUrl:state.selectedFileDataUrl};

        els.messageInput.value=''; els.messageInput.style.height='auto'; clearFile();
        showTyping();

        try {
            const res = await fetch('/api/chat', {method:'POST', headers:hdrs(), body:JSON.stringify(payload)});
            const data = await res.json();
            hideTyping();
            const reply = data.reply||"I'm here for you. Could you try again? 💜";
            const mood = data.mood||'neutral';
            addMsg(reply,'assistant'); scrollBottom();
            updateHeader(data.title||'Conversation', mood);

            if(data.remaining!==undefined){state.remaining=data.remaining;state.limit=data.limit;state.tier=data.tier;updateLimitBar();}
            if(data.limitReached){els.messageInput.disabled=true;els.messageInput.placeholder='Daily limit reached';els.sendBtn.disabled=true;}

            const conv = state.conversations.find(c=>c._id===state.activeConvId);
            if(conv){conv.title=data.title||conv.title;conv.lastMood=mood;}
            renderConversationList();
        } catch(e) {
            hideTyping();
            addMsg("Connection error. Please check your internet. 🌐",'assistant'); scrollBottom();
        }
    }

    function showTyping() {
        state.isTyping=true; els.sendBtn.disabled=true;
        const el=document.createElement('div'); el.className='typing-indicator'; el.id='typingEl';
        el.innerHTML='<div class="msg-avatar"><i class="fas fa-brain"></i></div><div class="typing-dots"><span></span><span></span><span></span></div>';
        els.messagesArea.appendChild(el); scrollBottom();
    }
    function hideTyping() { state.isTyping=false; els.sendBtn.disabled=false; const el=$('typingEl'); if(el)el.remove(); }

    function handleFileSelect(e) {
        const f=e.target.files?.[0]; if(!f)return;
        state.selectedFile=f;
        els.fileName.textContent=f.name;
        els.fileIcon.className=f.type.includes('image')?'fas fa-image':'fas fa-file-pdf';
        els.filePreview.classList.add('visible');
        const r=new FileReader(); r.onload=ev=>{state.selectedFileDataUrl=ev.target.result;}; r.readAsDataURL(f);
    }
    function clearFile() { state.selectedFile=null; state.selectedFileDataUrl=null; els.fileInput.value=''; els.filePreview.classList.remove('visible'); }

    function scrollBottom() { setTimeout(()=>{els.messagesArea.scrollTop=els.messagesArea.scrollHeight;},60); }
    function esc(t) { return t.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
    function fmt(t) {
        return esc(t)
            .replace(/!\[(.*?)\]\((data:image\/.*?;base64,.*?)\)/g,'<br><img src="$2" alt="$1" />')
            .replace(/\*\*(.+?)\*\*/g,'<strong>$1</strong>')
            .replace(/\*(.+?)\*/g,'<em>$1</em>')
            .replace(/`(.+?)`/g,'<code>$1</code>')
            .replace(/^[-•]\s+(.+)/gm,'<li>$1</li>')
            .replace(/(<li>.*<\/li>)/gs,'<ul>$1</ul>')
            .replace(/\n/g,'<br>');
    }

    if(document.readyState==='loading') document.addEventListener('DOMContentLoaded',init); else init();
})();
