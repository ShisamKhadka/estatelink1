// Toggle Password Visibility
function togglePassword() {
    const passwordField = document.getElementById("password");
    const toggleIcon = document.querySelector(".toggle-password");

    if (passwordField.type === "password") {
        passwordField.type = "text";
        toggleIcon.textContent = "static/image/eye.jpg"; 
    } else {
        passwordField.type = "password";
        toggleIcon.textContent = "static/image/eye open.jpg"; 
    }
}

// Add simple click animation to social buttons
document.querySelectorAll(".social-buttons button").forEach(button => {
    button.addEventListener("click", () => {
        button.classList.add("clicked");
        setTimeout(() => button.classList.remove("clicked"), 200);
    });
});
