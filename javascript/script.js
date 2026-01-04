// toggling password icon with an image
function togglePassword(fieldId, iconId) {
  const input = document.getElementById(fieldId);
  const icon = document.getElementById(iconId);

  if (input.type === "password") {
    input.type = "text";
    icon.src = "static/image/eye.jpg";  //  Closed
  } else {
    input.type = "password";
    icon.src = "static/image/eye open.jpg";  //  Open
  }
}


// 🔹 Validate form before submission
document.addEventListener("DOMContentLoaded", () => {
  const form = document.querySelector("form");
  const password = document.getElementById("password");
  const confirmPassword = document.getElementById("confirm_password");

  form.addEventListener("submit", (event) => {
    if (password.value !== confirmPassword.value) {
      event.preventDefault(); // Stop form submission
      alert("Passwords do not match!");
    }
  });
});

