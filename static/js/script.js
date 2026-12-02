/* =================================
   MOCK INTERVIEW
================================= */

function selectMockQuestion(button) {

    // Remove selected class from all questions
    const questions = document.querySelectorAll(".mock-question");

    questions.forEach(function (question) {
        question.classList.remove("selected");
    });


    // Add selected class to clicked question
    button.classList.add("selected");


    // Get question text
    const questionText = button.querySelector("span:last-child").textContent.trim();


    // Put question inside input
    const selectedQuestion =
        document.getElementById("selected_question");

    if (selectedQuestion) {
        selectedQuestion.value = questionText;
    }


    // Focus answer box
    const answerBox = document.getElementById("answer");

    if (answerBox) {
        answerBox.focus();
    }
}


/* =================================
   FLASH MESSAGE
================================= */

document.addEventListener("DOMContentLoaded", function () {

    const flashMessages =
        document.querySelectorAll(".flash-message");


    flashMessages.forEach(function (message) {

        setTimeout(function () {

            message.style.opacity = "0";
            message.style.transform = "translateX(20px)";
            message.style.transition = "0.4s ease";


            setTimeout(function () {
                message.remove();
            }, 400);

        }, 3500);

    });

});
function openLogoutModal() {
    const modal = document.getElementById("logoutModal");

    if (modal) {
        modal.classList.add("show");
        document.body.style.overflow = "hidden";
    }
}

function closeLogoutModal() {
    const modal = document.getElementById("logoutModal");

    if (modal) {
        modal.classList.remove("show");
        document.body.style.overflow = "";
    }
}
document.addEventListener("DOMContentLoaded", function () {

    const progressBars = document.querySelectorAll(
        ".mock-progress-fill[data-progress]"
    );

    progressBars.forEach(function (bar) {

        const progress = bar.getAttribute("data-progress");

        bar.style.width = progress + "%";

    });

});