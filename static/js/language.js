async function changeLanguage() {

    let lang = document.getElementById("language").value;

    localStorage.setItem("language", lang);

    const response = await fetch("/static/lang/" + lang + ".json");
    const data = await response.json();

    document.getElementById("navbarTitle").innerHTML = data.navbarTitle;
    document.getElementById("pageTitle").innerHTML = data.pageTitle;
    document.getElementById("pageDescription").innerHTML = data.pageDescription;
    document.getElementById("browseBtn").innerHTML = data.browseBtn;
    document.getElementById("cameraBtn").innerHTML = data.cameraBtn;
    document.getElementById("detectBtn").innerHTML = data.detectBtn;
    document.getElementById("voiceBtn").innerHTML = data.voiceBtn;
    document.getElementById("printBtn").innerHTML = data.printBtn;
    document.getElementById("analyzeBtn").innerHTML = data.analyzeBtn;
}

window.onload = function () {

    let lang = localStorage.getItem("language") || "en";

    document.getElementById("language").value = lang;

    changeLanguage();
};