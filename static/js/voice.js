function speakResult() {

    let result = document.getElementById("aiResult");

    if (!result) {
        alert("Result not found!");
        return;
    }

    let text = "Detected disease is " + result.innerText;

    let speech = new SpeechSynthesisUtterance(text);

    speech.lang = "en-US";
    speech.rate = 1;
    speech.pitch = 1;
    speech.volume = 1;

    window.speechSynthesis.speak(speech);
}