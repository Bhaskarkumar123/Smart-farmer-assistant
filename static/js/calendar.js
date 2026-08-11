// ==========================================
// SMART FARMING CALENDAR
// ==========================================


// ===============================
// Search Month
// ===============================

const searchBox = document.getElementById("monthSearch");

searchBox.addEventListener("keyup", function () {

    let value = this.value.toLowerCase();

    let cards = document.querySelectorAll(".month-card");

    cards.forEach(card => {

        let month = card.querySelector("h3").innerText.toLowerCase();

        if(month.includes(value)){

            card.style.display = "block";

        }
        else{

            card.style.display = "none";

        }

    });

});


// ===============================
// AI Recommendation Data
// ===============================

const farmingGuide = {

    "january":{

        crop:"Wheat, Mustard",

        harvest:"Potato",

        fertilizer:"Urea",

        irrigation:"Light Irrigation",

        weather:"Cold & Dry",

        tip:"January is the best month for wheat cultivation. Avoid over-irrigation and protect crops from frost."

    },

    "february":{

        crop:"Vegetables",

        harvest:"Mustard",

        fertilizer:"DAP",

        irrigation:"Regular Irrigation",

        weather:"Cool",

        tip:"Maintain soil moisture and monitor vegetable pests."

    },

    "march":{

        crop:"Maize",

        harvest:"Wheat",

        fertilizer:"NPK",

        irrigation:"Medium",

        weather:"Warm",

        tip:"Prepare fields for summer crops and harvest wheat on time."

    },

    "april":{

        crop:"Groundnut",

        harvest:"Vegetables",

        fertilizer:"Compost",

        irrigation:"Frequent",

        weather:"Hot",

        tip:"Increase irrigation frequency because temperature starts rising."

    },

    "may":{

        crop:"Cotton",

        harvest:"Groundnut",

        fertilizer:"Organic Fertilizer",

        irrigation:"High",

        weather:"Very Hot",

        tip:"Use mulch to reduce water loss."

    },

    "june":{

        crop:"Paddy",

        harvest:"Maize",

        fertilizer:"Nitrogen",

        irrigation:"Rain-fed",

        weather:"Monsoon",

        tip:"Ideal month for paddy transplantation."

    },

    "july":{

        crop:"Paddy",

        harvest:"-",

        fertilizer:"Urea",

        irrigation:"Heavy Rain",

        weather:"Rainy",

        tip:"Avoid spraying pesticides before rainfall."

    },

    "august":{

        crop:"Paddy",

        harvest:"Vegetables",

        fertilizer:"Potash",

        irrigation:"Rain-fed",

        weather:"Rainy",

        tip:"Watch for fungal diseases due to humidity."

    },

    "september":{

        crop:"Mustard",

        harvest:"Paddy",

        fertilizer:"DAP",

        irrigation:"Medium",

        weather:"Pleasant",

        tip:"Prepare land for Rabi season."

    },

    "october":{

        crop:"Wheat",

        harvest:"Rice",

        fertilizer:"Compost",

        irrigation:"Low",

        weather:"Cool",

        tip:"Excellent month for sowing wheat."

    },

    "november":{

        crop:"Potato",

        harvest:"Mustard",

        fertilizer:"NPK",

        irrigation:"Regular",

        weather:"Cold",

        tip:"Protect potato plants from early frost."

    },

    "december":{

        crop:"Peas",

        harvest:"Potato",

        fertilizer:"Organic",

        irrigation:"Low",

        weather:"Winter",

        tip:"Use organic manure to improve soil fertility."

    }

};


// ===============================
// Modal Details
// ===============================

const modal = document.getElementById("monthModal");

document.querySelectorAll(".calendar-card .btn").forEach(btn=>{

    btn.addEventListener("click",function(){

        let month = this.parentElement.querySelector("h3")
                     .innerText
                     .replace("📅","")
                     .trim()
                     .toLowerCase();

        let info = farmingGuide[month];

        modal.querySelector(".modal-title").innerHTML =
        "📅 " + month.charAt(0).toUpperCase() + month.slice(1);

        modal.querySelector(".modal-body").innerHTML = `

        <h5>🌱 Crop to Sow</h5>

        <p>${info.crop}</p>

        <hr>

        <h5>🌾 Harvest</h5>

        <p>${info.harvest}</p>

        <hr>

        <h5>🧪 Fertilizer</h5>

        <p>${info.fertilizer}</p>

        <hr>

        <h5>💧 Irrigation</h5>

        <p>${info.irrigation}</p>

        <hr>

        <h5>🌤 Weather</h5>

        <p>${info.weather}</p>

        <hr>

        <h5>🤖 AI Recommendation</h5>

        <div class="alert alert-success">

            ${info.tip}

        </div>

        `;

    });

});


// ===============================
// Welcome Animation
// ===============================

window.onload=function(){

    document.querySelectorAll(".calendar-card").forEach((card,index)=>{

        card.style.opacity="0";

        card.style.transform="translateY(30px)";

        setTimeout(()=>{

            card.style.transition=".5s";

            card.style.opacity="1";

            card.style.transform="translateY(0px)";

        },index*100);

    });

};

// ==============================
// Current Season
// ==============================

const month = new Date().getMonth() + 1;

let season = "";

if(month>=6 && month<=10){

    season="🌾 Kharif Season";

}
else if(month>=11 || month<=3){

    season="🌱 Rabi Season";

}
else{

    season="☀ Zaid Season";

}

document.getElementById("currentSeason").innerHTML=season;


// ==============================
// Weather Badge
// ==============================

// =========================================
// Dynamic Weather Badge
// =========================================

const weatherData = [

    {
        name: "☀️ Sunny",
        class: "weather-sunny"
    },

    {
        name: "🌧 Rainy",
        class: "weather-rainy"
    },

    {
        name: "☁️ Cloudy",
        class: "weather-cloudy"
    },

    {
        name: "🌿 Pleasant",
        class: "weather-pleasant"
    }

];

const randomWeather = weatherData[Math.floor(Math.random() * weatherData.length)];

const badge = document.getElementById("weatherBadge");

badge.innerHTML = randomWeather.name;

badge.className = "badge fs-6 " + randomWeather.class;

// ==============================
// AI Smart Tips
// ==============================

const tips=[

"💧 Water crops early in the morning.",

"🌱 Use organic fertilizer whenever possible.",

"🌾 Monitor pest attacks every week.",

"🚜 Rotate crops to improve soil fertility.",

"🌿 Avoid over-irrigation during rainy season.",

"🧪 Test soil before fertilizer application."

];

document.getElementById("tipText").innerHTML=

tips[Math.floor(Math.random()*tips.length)];

// ==========================================
// Farming Tips Carousel
// ==========================================

const tipText = document.getElementById("tipText");

if (tipText) {

    const farmingTips = [

        "💧 Water crops early in the morning to reduce evaporation.",

        "🌱 Use organic compost to improve soil fertility naturally.",

        "🐛 Regularly inspect leaves for pests and diseases.",

        "🌾 Rotate crops every season to maintain soil nutrients.",

        "🧪 Test your soil before applying fertilizers.",

        "🌧 Avoid pesticide spraying before heavy rainfall.",

        "🚜 Clean farm tools regularly to prevent disease spread.",

        "🌿 Remove weeds frequently to reduce competition.",

        "☀️ Mulching helps retain soil moisture during summer.",

        "📈 Check market prices before harvesting your crops."

    ];

    let currentTip = 0;

    function changeTip() {

        tipText.style.opacity = "0";

        setTimeout(() => {

            tipText.innerHTML = farmingTips[currentTip];

            tipText.style.opacity = "1";

            currentTip = (currentTip + 1) % farmingTips.length;

        }, 300);

    }

    changeTip();

    setInterval(changeTip, 5000);

}

// ==========================================
// Today's Farming Quote
// ==========================================

const quoteElement = document.getElementById("todayQuote");

if (quoteElement) {

    const quotes = [

        "🌾 The farmer is the backbone of every nation.",

        "🌱 Healthy soil produces healthy crops.",

        "💧 Water saved today is harvest gained tomorrow.",

        "🚜 Smart farming begins with smart planning.",

        "🌿 Nature rewards those who care for the land.",

        "☀️ Every sunrise brings a new opportunity to grow.",

        "🌾 A good harvest starts with patience and dedication.",

        "🌱 Farming feeds the world; respect every seed you sow.",

        "🌧 Rain is a blessing, but planning is greater.",

        "🚜 Technology and tradition together create successful farming."

    ];

    const randomQuote = quotes[Math.floor(Math.random() * quotes.length)];

    quoteElement.innerHTML = randomQuote;

}

// ==========================================
// Farming Progress Animation
// ==========================================

const progressItems = [

    {
        id:"landProgress",
        value:100
    },

    {
        id:"seedProgress",
        value:80
    },

    {
        id:"waterProgress",
        value:60
    },

    {
        id:"harvestProgress",
        value:20
    }

];

progressItems.forEach(item=>{

    let bar = document.getElementById(item.id);

    if(bar){

        bar.style.width="0%";

        setTimeout(()=>{

            bar.style.width=item.value+"%";

        },300);

    }

});

// ==========================================
// Market Animation
// ==========================================

document.querySelectorAll(".market-item").forEach((item,index)=>{

    item.style.opacity="0";

    item.style.transform="translateX(-30px)";

    setTimeout(()=>{

        item.style.transition=".5s";

        item.style.opacity="1";

        item.style.transform="translateX(0px)";

    },index*200);

});

// ==========================================
// calender
// ==========================================

const monthNames = [

"January","February","March","April","May","June",

"July","August","September","October","November","December"

];

const farmingEvents={

5:"🌱 Sowing",

10:"💧 Irrigation",

15:"🧪 Fertilizer",

20:"🐛 Pest Check",

25:"🌾 Harvest"

};

let current=new Date();

function renderCalendar(){

    const year=current.getFullYear();

    const month=current.getMonth();

    document.getElementById("calendarTitle").innerHTML=

    monthNames[month]+" "+year;

    const firstDay=new Date(year,month,1).getDay();

    const lastDate=new Date(year,month+1,0).getDate();

    let html="";

    let date=1;

    for(let i=0;i<6;i++){

        html+="<tr>";

        for(let j=0;j<7;j++){

            if(i===0 && j<firstDay){

                html+="<td></td>";

            }

            else if(date>lastDate){

                html+="<td></td>";

            }

            else{

                let cls="";

                const today=new Date();

                if(

                    date===today.getDate()

                    && month===today.getMonth()

                    && year===today.getFullYear()

                ){

                    cls="today";

                }

                html+=`<td class="${cls}">

                <strong>${date}</strong><br>

                ${farmingEvents[date]??""}

                </td>`;

                date++;

            }

        }

        html+="</tr>";

    }

    document.getElementById("calendarBody").innerHTML=html;

}

renderCalendar();

document.getElementById("prevMonth").onclick=function(){

    current.setMonth(current.getMonth()-1);

    renderCalendar();

}

document.getElementById("nextMonth").onclick=function(){

    current.setMonth(current.getMonth()+1);

    renderCalendar();

}