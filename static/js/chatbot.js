// ===========================================
// SMART FARMER AI CHATBOT
// Phase-1 Frontend JS
// ===========================================


// Chat Body
const chatBody = document.getElementById("chatBody");

// Input
const userMessage = document.getElementById("userMessage");

// Send Button
const sendBtn = document.getElementById("sendBtn");

// Image Upload
const imageBtn = document.getElementById("imageUploadBtn");
const imageInput = document.getElementById("imageInput");

// Preview
const imagePreview = document.getElementById("imagePreview");
const previewImg = document.getElementById("previewImg");

// Voice
const voiceBtn = document.getElementById("voiceBtn");

// New Chat
const newChat = document.getElementById("newChat");

// Quick Buttons
const quickBtns = document.querySelectorAll(".quick-btn");


// ===========================================
// Scroll Bottom
// ===========================================

function scrollBottom(){

    chatBody.scrollTop = chatBody.scrollHeight;

}


// ===========================================
// User Message
// ===========================================

function addUserMessage(message){

    let html = `

    <div class="message user-message fade-chat">

        <div class="message-box">

            ${message}

        </div>

    </div>

    `;

    chatBody.insertAdjacentHTML("beforeend",html);

    scrollBottom();

}


// ===========================================
// AI Message
// ===========================================

function addAIMessage(message){

    let html = `

    <div class="message ai-message fade-chat">

        <div class="avatar">

            🤖

        </div>

        <div class="message-box">

            ${message}

        </div>

    </div>

    `;

    chatBody.insertAdjacentHTML("beforeend",html);

    scrollBottom();

}


// ===========================================
// Typing Animation
// ===========================================

function showTyping(){

    let typing = `

    <div class="message ai-message"

         id="typingBox">

        <div class="avatar">

            🤖

        </div>

        <div class="message-box">

            <div class="typing">

                <span></span>

                <span></span>

                <span></span>

            </div>

        </div>

    </div>

    `;

    chatBody.insertAdjacentHTML("beforeend",typing);

    scrollBottom();

}


// ===========================================
// Remove Typing
// ===========================================

function removeTyping(){

    let box = document.getElementById("typingBox");

    if(box){

        box.remove();

    }

}


// ===========================================
// Send Message
// ===========================================

function sendMessage() {
    
   // ======================================
// IMAGE DETECTION
// ======================================

if(imageInput.files.length > 0){

    let formData = new FormData();

    formData.append("image", imageInput.files[0]);

    showTyping();

    fetch("/predict_disease",{

        method:"POST",

        body:formData

    })

    .then(res=>res.json())

    .then(data=>{

        removeTyping();

        if(data.status=="success"){

            let reply=data.reply.replace(/\n/g,"<br>");

            addAIMessage(reply);

        }

        else{

            addAIMessage("❌ "+data.reply);

        }

        // Clear Image
        imageInput.value="";

        imagePreview.style.display="none";

    })

    .catch(err=>{

        removeTyping();

        console.log(err);

    });

    return;

} 

    let text = userMessage.value.trim();

    if (text == "") return;

    // User Message
    addUserMessage(text);
    
    // Clear Input
    userMessage.value = "";

    // Show Typing Animation
    showTyping();

    // Disable Send Button
    sendBtn.disabled = true;

    let formData = new FormData();
    formData.append("message", text);
    if (imageInput.files.length > 0){
        formData.append("image", imageInput.files[0]);
    }

    // Send Message to Backend
    fetch("/chat", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            message: text
        })

    })

    .then(response => response.json())

    .then(data => {

        // Remove Typing Animation
        removeTyping();

        // Enable Send Button
        sendBtn.disabled = false;

        if (data.status === "success") {

            // Convert new lines into <br>
            let reply = data.reply.replace(/\n/g, "<br>");

            addAIMessage(reply);
            loadHistory();
        } else {

            addAIMessage("❌ " + data.reply);

        }

    })

    .catch(error => {

        // Remove Typing Animation
        removeTyping();

        // Enable Send Button
        sendBtn.disabled = false;

        console.error(error);

        addAIMessage("⚠️ Unable to connect to Smart Farmer AI.");

    });

}


// ===========================================
// Send Button
// ===========================================

sendBtn.addEventListener("click",sendMessage);
userMessage.addEventListener("keypress", function(e) {

    if (e.key === "Enter") {

        sendMessage();

    }

});

// ======================================
// CHAT HISTORY
// ======================================

let history = [];

function loadHistory(){

    fetch("/chat_history")

    .then(res=>res.json())

    .then(data=>{

        if(Array.isArray(data)){

            history=data;

            renderHistory();

        }

    })

    .catch(err=>console.log(err));

}
loadHistory();

// ======================================
// Render History
// ======================================

function renderHistory() {

    const list = document.getElementById("historyList");

    if (!list) return;

    list.innerHTML = "";

    history.forEach(chat => {

        list.innerHTML += `

        <div class="history-item d-flex justify-content-between align-items-center"
             data-id="${chat.id}">

            <span class="history-title-text">

                🌾 ${chat.title}

            </span>

            <div class="dropdown">

                <button class="btn btn-sm text-white"
                        data-bs-toggle="dropdown">

                    <i class="bi bi-three-dots-vertical"></i>

                </button>

                <ul class="dropdown-menu">

                    <li>

                        <button
                            class="dropdown-item delete-history"
                            data-id="${chat.id}">

                            🗑 Delete

                        </button>

                    </li>

                </ul>

            </div>

        </div>

        `;

    });

}

// ======================================
// Delete History
// ======================================

document.addEventListener("click",function(e){

    const btn = e.target.closest(".delete-history");
    if(btn){  

        let id = e.target.dataset.id;

        fetch("/chat_history/delete/" + id,{

            method:"POST"

        })

        .then(res => res.json())

        .then(data=>{

            history = history.filter(item => item.id != id);

            renderHistory();

        });
    }
    

});
// ===========================================
// Image Upload
// ===========================================

imageBtn.addEventListener("click",function(){

    imageInput.click();

});


imageInput.addEventListener("change",function(){

    let file = this.files[0];

    if(!file) return;

    let reader = new FileReader();

    reader.onload=function(e){

        imagePreview.style.display="block";

        previewImg.src=e.target.result;

    }

    reader.readAsDataURL(file);

});


// ===========================================
// Voice
// ===========================================

voiceBtn.addEventListener("click",function(){

    alert("Voice Chat Coming Soon 🎤");

});


// ===========================================
// New Chat
// ===========================================

newChat.addEventListener("click",function(){
     chatBody.innerHTML="";
     userMessage.value="";

})


// ===========================================
// Quick Buttons
// ===========================================

quickBtns.forEach(function(btn){

    btn.addEventListener("click",function(){

        userMessage.value=this.innerText;

        userMessage.focus();

    });

});


// ===========================================
// Initial Scroll
// ===========================================

scrollBottom();