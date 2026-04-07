document.getElementById("loginForm").addEventListener("submit", function (e) {
    e.preventDefault();

    const email = document.getElementById("email").value;
    const password = document.getElementById("password").value;
    const messageBox = document.getElementById("messageBox");

    fetch("/login_user", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email, password: password })
    })
    .then(response => response.json())
    .then(data => {
        messageBox.style.display = "block";
        if (data.status === "success") {
            messageBox.className = "success-msg";
            messageBox.innerText = "✅ Login Successful! Redirecting...";
            
            // Redirect after 1.5 seconds
            setTimeout(() => {
                window.location.href = "/upload_audio";
            }, 1500);
        } else {
            messageBox.className = "error-msg";
            messageBox.innerText = "❌ User does not exist. Please register.";
        }
    })
    .catch(error => {
        console.error("Error:", error);
    });
});
function togglePass(inputId, icon) {
    const passwordInput = document.getElementById(inputId);
    
    if (passwordInput.type === "password") {
        passwordInput.type = "text";
        // Change icon to eye-slash
        icon.classList.remove("fa-eye");
        icon.classList.add("fa-eye-slash");
    } else {
        passwordInput.type = "password";
        // Change icon back to eye
        icon.classList.remove("fa-eye-slash");
        icon.classList.add("fa-eye");
    }
}

// Your existing document.getElementById("loginForm").addEventListener code follows...