
/*=========================================================
        SMART FARMER WEATHER DASHBOARD V6
=========================================================*/


// =====================================
// GPS LOCATION
// =====================================

function getLocation(){
    if(navigator.geolocation){
        navigator.geolocation.getCurrentPosition(
            showPosition,
            showError
        );
    }

    else{
        alert("Geolocation is not supported.");
    }
}

function showPosition(position){
    document.getElementById("latitude").value =
    position.coords.latitude;
    document.getElementById("longitude").value =
    position.coords.longitude;
    document.forms[0].submit();
}

function showError(){
    alert("Unable to fetch current location.");
}



// =====================================
// LIVE DATE & TIME
// =====================================

function updateClock(){
    const now = new Date();
    const options = {
        weekday:"long",
        year:"numeric",
        month:"long",
        day:"numeric"
    };

    const dateElement =
    document.getElementById("currentDate");
    const timeElement =
    document.getElementById("currentTime");

    if(dateElement){
        dateElement.innerHTML =
        now.toLocaleDateString("en-IN",options);
    }

    if(timeElement){
        timeElement.innerHTML =
        now.toLocaleTimeString();
    }

}

setInterval(updateClock,1000);
updateClock();


// =====================================
// WEATHER ICON
// =====================================

const weatherText =
document.getElementById("weatherText");

const weatherIcon =
document.getElementById("weatherIcon");

if(weatherText && weatherIcon){
    const text =
    weatherText.innerText.toLowerCase();
    if(text.includes("clear")){
        weatherIcon.src =
        "https://openweathermap.org/img/wn/01d@4x.png";
    }
    else if(text.includes("cloud")){
        weatherIcon.src =
        "https://openweathermap.org/img/wn/03d@4x.png";
    }
    else if(text.includes("rain")){
        weatherIcon.src =
        "https://openweathermap.org/img/wn/10d@4x.png";
    }
    else if(text.includes("storm")){
        weatherIcon.src =
        "https://openweathermap.org/img/wn/11d@4x.png";
    }
    else if(text.includes("snow")){
        weatherIcon.src =
        "https://openweathermap.org/img/wn/13d@4x.png";
    }
    else if(text.includes("mist")){
        weatherIcon.src =
        "https://openweathermap.org/img/wn/50d@4x.png";
    }
    else{
        weatherIcon.src =
        "https://openweathermap.org/img/wn/02d@4x.png";
    }
}


// =====================================
// DYNAMIC BACKGROUND
// =====================================

if(weatherText){
    const text = weatherText.innerText.toLowerCase();
    const body = document.body;

    if(text.includes("clear")){
        body.style.backgroundImage =
        "linear-gradient(rgba(0,0,0,.35),rgba(0,0,0,.35)),url('/static/images/sunny.avif')";
    }

    else if(text.includes("cloud")){
        body.style.backgroundImage =
        "linear-gradient(rgba(0,0,0,.40),rgba(0,0,0,.40)),url('/static/images/weather.jpeg')";
    }

    else if(text.includes("rain")){
        body.style.backgroundImage =
        "linear-gradient(rgba(0,0,0,.45),rgba(0,0,0,.45)),url('/static/images/rain.jpg')";
    }

    else if(text.includes("storm")){
        body.style.backgroundImage =
        "linear-gradient(rgba(0,0,0,.50),rgba(0,0,0,.50)),url('/static/images/strom.webp')";
    }
}

// =====================================
// WIDGET ANIMATION
// =====================================

const widgets =
document.querySelectorAll(".widget");

widgets.forEach(function(card,index){
    card.style.opacity="0";
    card.style.transform="translateY(40px)";
    setTimeout(function(){
        card.style.transition=".6s";
        card.style.opacity="1";
        card.style.transform="translateY(0px)";
    },index*120);
});


// =====================================
// FORECAST ANIMATION
// =====================================

const forecastCards =
document.querySelectorAll(".forecast-card");

forecastCards.forEach(function(card,index){
    card.style.opacity="0";
    card.style.transform="scale(.8)";
    setTimeout(function(){
        card.style.transition=".5s";
        card.style.opacity="1";
        card.style.transform="scale(1)";
    },index*150);
});


// =====================================
// HOURLY CARD ANIMATION
// =====================================

const hourCards =
document.querySelectorAll(".hour-card");
hourCards.forEach(function(card,index){
    card.style.opacity="0";
    card.style.transform="translateX(40px)";
    setTimeout(function(){
        card.style.transition=".5s";
        card.style.opacity="1";
        card.style.transform="translateX(0px)";
    },index*100);
});


// =====================================
// CHART.JS
// =====================================

const chartCanvas =
document.getElementById("tempChart");

if(chartCanvas){
    const labels =
    JSON.parse(chartCanvas.dataset.labels || "[]");
    const temp =
    JSON.parse(chartCanvas.dataset.temp || "[]");
    new Chart(chartCanvas,{
        type:"line",
        data:{
            labels:labels,
            datasets:[{
                label:"Temperature",
                data:temp,
                borderWidth:4,
                fill:true,
                tension:.4
            }]
        },

        options:{
            responsive:true,
            plugins:{
                legend:{
                    display:false
                }

            },
            scales:{
                y:{
                    beginAtZero:false
                }
            }
        }
    });
}

function previewFile(event){
const file=event.target.files[0];
if(file){
const reader=new FileReader();
reader.onload=function(e){
document.getElementById("previewImage").src=e.target.result;
}

reader.readAsDataURL(file);

}

}

// Drag & Drop //
const dropArea=document.getElementById("dropArea");
if(dropArea){
dropArea.addEventListener("dragover",(e)=>{
e.preventDefault();
dropArea.style.borderColor="yellow";
});

dropArea.addEventListener("dragleave",()=>{
dropArea.style.borderColor="#4CAF50";
});

dropArea.addEventListener("drop",(e)=>{
e.preventDefault();
const files=e.dataTransfer.files;
document.getElementById("leafImage").files=files;
previewFile({target:{files:files}});
});

}

//Camera Capture//
function openCamera(){
document.getElementById("leafImage").setAttribute("capture","environment");
document.getElementById("leafImage").click();

}

// ============================
// Upload Card
// ============================

document.getElementById("uploadCard").onclick=function(){
document.getElementById("uploadSection").scrollIntoView({
behavior:"smooth"
});
};

// ============================
// Result Card
// ============================

document.getElementById("resultCard").onclick=function(){
    new bootstrap.Modal(
       document.getElementById("resultModal")
    ).show();
};

// ============================
// Analysis card
// ============================

document.getElementById("analysisCard").onclick = function(){
    new bootstrap.Modal(
        document.getElementById("analysisModal")
    ).show();
};

// =====================================
// AI Analysis Camera
// =====================================

const analysisCard = document.getElementById("analysisCard");
const cameraModal = new bootstrap.Modal(
    document.getElementById("cameraModal")
);

const cameraVideo = document.getElementById("camera");
const cameraCanvas = document.getElementById("canvas");
const cameraPreview = document.getElementById("preview");
analysisCard.addEventListener("click", async function(){
    cameraModal.show();
    try{
        const stream = await navigator.mediaDevices.getUserMedia({
            video:{
                facingMode:"environment"
            }
        });
        cameraVideo.srcObject = stream;
    }
    catch(error){
        alert("Camera Permission Denied!");
        console.log(error);
    }
});

document.getElementById("captureBtn").addEventListener("click",function(){
    cameraCanvas.width = cameraVideo.videoWidth;
    cameraCanvas.height = cameraVideo.videoHeight;
    cameraCanvas
    .getContext("2d")
    .drawImage(cameraVideo,0,0);
    cameraPreview.src = cameraCanvas.toDataURL("image/png");
    cameraPreview.style.display = "block";
    document.getElementById("predictBtn").style.display = "inline-block";
});


// ================================
// Scroll Reveal Animation
// ================================

function reveal(){

    const reveals=document.querySelectorAll(".reveal");

    reveals.forEach((item)=>{

        const windowHeight=window.innerHeight;

        const revealTop=item.getBoundingClientRect().top;

        const revealPoint=120;

        if(revealTop<windowHeight-revealPoint){

            item.classList.add("active");

        }

    });

}

function printReport() {

    const report = document.getElementById("reportSection").innerHTML;

    const printWindow = window.open("", "_blank");

    printWindow.document.write(`
        <html>
        <head>

            <title>AI Crop Recommendation Report</title>

            <style>

                body{
                    font-family:Arial,sans-serif;
                    padding:40px;
                    line-height:1.8;
                }

                h1,h2,h3,h4{
                    color:#2e7d32;
                }

                table{
                    width:100%;
                    border-collapse:collapse;
                }

                table,th,td{
                    border:1px solid #ccc;
                    padding:10px;
                }

            </style>

        </head>

        <body>

            ${report}

        </body>

        </html>
    `);

    printWindow.document.close();

    printWindow.focus();

    printWindow.print();

    printWindow.close();

}

window.addEventListener("scroll",reveal);

reveal();

fetch("/market?state="+state+
"&district="+district+
"&crop="+crop)

// =====================================
// AUTO REFRESH
// =====================================

setTimeout(function(){
    location.reload();  
},300000);
