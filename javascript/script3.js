document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector(".contact-form");

    form.addEventListener("submit", function (e) {
        const email = form.querySelector("input[name='email']").value;
        if (!email.includes("@")) {
            e.preventDefault();
            alert("Please enter a valid email address.");
        }
    });
});
