function openEmailForm(name) {
    // Find the card of the clicked button
    const card = event.target.closest(".card");
    const emailForm = card.querySelector(".email-form");
    const contactInfo = card.querySelector(".contact-info");

    // Hide contact info if visible
    contactInfo.classList.add("hidden");

    // Toggle email form
    emailForm.classList.toggle("hidden");
}

function showContact(name, phone) {
    // Find the card of the clicked button
    const card = event.target.closest(".card");
    const contactInfo = card.querySelector(".contact-info");
    const emailForm = card.querySelector(".email-form");

    // Hide email form if visible
    emailForm.classList.add("hidden");

    // Show contact info
    contactInfo.innerHTML = `<strong>${name}</strong><br>Phone: ${phone}<br>Email: realtor@example.com`;
    contactInfo.classList.remove("hidden");
}
