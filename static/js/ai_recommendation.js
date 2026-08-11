// ======================================================
// AI Crop Recommendation Form
// ======================================================

const form = document.querySelector("form");
const loadingBox = document.getElementById("loadingBox");
const predictBtn = document.querySelector(".predict-btn");

// ==============================================
// Show Loading Animation
// ==============================================

if (form) {

    form.addEventListener("submit", function (e) {

        // Simple validation
        const inputs = form.querySelectorAll("input");

        let valid = true;

        inputs.forEach(input => {

            if (input.value.trim() === "") {

                valid = false;

            }

        });

        if (!valid) {

            e.preventDefault();

            alert("Please fill all fields.");

            return;

        }

        // Disable button

        predictBtn.disabled = true;

        predictBtn.innerHTML = `
        <span class="spinner-border spinner-border-sm"></span>
        Predicting...
        `;

        // Show Loading

        loadingBox.style.display = "block";

    });

}


// ==============================================
// Input Animation
// ==============================================

document.querySelectorAll(".form-control").forEach(input => {

    input.addEventListener("focus", function () {

        this.style.transform = "scale(1.02)";

    });

    input.addEventListener("blur", function () {

        this.style.transform = "scale(1)";

    });

});


// ==============================================
// Number Validation
// ==============================================

document.querySelectorAll("input[type='number']").forEach(input => {

    input.addEventListener("input", function () {

        if (this.value < 0) {

            this.value = "";

        }

    });

});


// ==============================================
// Welcome Animation
// ==============================================

window.onload = function () {

    document.querySelectorAll(".feature-box,.ai-card,.guide-card")
    .forEach((card, index) => {

        card.style.opacity = "0";

        card.style.transform = "translateY(40px)";

        setTimeout(() => {

            card.style.transition = ".6s";

            card.style.opacity = "1";

            card.style.transform = "translateY(0px)";

        }, index * 150);

    });

};