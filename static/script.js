const resumeInput = document.getElementById("resume");
const fileName = document.getElementById("fileName");
const uploadArea = document.querySelector(".upload-area");
const resumeForm = document.getElementById("resumeForm");
const analyzeBtn = document.getElementById("analyzeBtn");


resumeInput.addEventListener("change", function () {

    if (this.files.length > 0) {

        const file = this.files[0];

        fileName.textContent = "Selected: " + file.name;

        fileName.style.color = "#00d4ff";

    } else {

        fileName.textContent = "No file selected";

    }

});


/* Drag and Drop */

uploadArea.addEventListener("dragover", function (event) {

    event.preventDefault();

    uploadArea.style.borderColor = "#7c6cff";

});


uploadArea.addEventListener("dragleave", function () {

    uploadArea.style.borderColor =
        "rgba(255, 255, 255, 0.15)";

});


uploadArea.addEventListener("drop", function (event) {

    event.preventDefault();

    const files = event.dataTransfer.files;

    if (files.length > 0) {

        resumeInput.files = files;

        fileName.textContent =
            "Selected: " + files[0].name;

        fileName.style.color = "#00d4ff";

    }

});


/* Loading state */

resumeForm.addEventListener("submit", function () {

    analyzeBtn.innerHTML = "Analyzing Resume...";

    analyzeBtn.disabled = true;

});