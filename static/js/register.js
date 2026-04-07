// document.getElementById("registerForm").addEventListener("submit", function (e) {
//     e.preventDefault(); // stop page refresh

//     const username = document.getElementById("username").value.trim();
//     const email = document.getElementById("email").value.trim();
//     const password = document.getElementById("password").value;
//     const confirmPassword = document.getElementById("confirmPassword").value;

//     const messageBox = document.getElementById("messageBox");

//     // Reset message
//     messageBox.style.display = "block";

//     // Validation
//     if (username === "" || email === "" || password === "" || confirmPassword === "") {
//         messageBox.innerText = "❌ Please fill all fields";
//         messageBox.className = "error-msg";
//         return;
//     }

//     if (password !== confirmPassword) {
//         messageBox.innerText = "❌ Passwords do not match";
//         messageBox.className = "error-msg";
//         return;
//     }

//     //SEND DATA TO BACKEND
//     fetch("/register", {
//         method: "POST",
//         headers: {
//             "Content-Type": "application/json"
//         },
//         body: JSON.stringify({
//             username: username,
//             email: email,
//             password: password
//         })
//     })
//     .then(response => response.json())
//     .then(data => {

//         if (data.status === "success") {
//             messageBox.className = "success-msg";
//             messageBox.innerText = "✅ " + data.message;
//             document.getElementById("registerForm").reset();
//         } else {
//             messageBox.className = "error-msg";
//             messageBox.innerText = "❌ " + data.message;
//         }

//     })
//     .catch(error => {
//         messageBox.className = "error-msg";
//         messageBox.innerText = "❌ Server error!";
//         console.error(error);
//     });
//     // SUCCESS
//     // messageBox.className = "success-msg";
//     // messageBox.innerText = "You have successfully registered!";
//     // messageBox.style.display = "block";
//     // error
//     // messageBox.className = "error-msg";
//     // messageBox.innerText = "Passwords do not match!";
//     // messageBox.style.display = "block";


    

//     // Optional: clear form
//     // document.getElementById("registerForm").reset();
// });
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

// Your existing registration submit listener stays below this...
document.getElementById("registerForm").addEventListener("submit", function (e) {
    e.preventDefault();

    const username = document.getElementById("username").value.trim();
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;
    const confirmPassword = document.getElementById("confirmPassword").value;

    const messageBox = document.getElementById("messageBox");
    messageBox.style.display = "block";

    if (username === "" || email === "" || password === "" || confirmPassword === "") {
        messageBox.innerText = "❌ Please fill all fields";
        messageBox.className = "error-msg";
        return;
    }

    if (password !== confirmPassword) {
        messageBox.innerText = "❌ Passwords do not match";
        messageBox.className = "error-msg";
        return;
    }

    // 🔥 SEND DATA TO FLASK
    fetch("/register_user", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            username: username,
            email: email,
            password: password
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.status === "success") {
            messageBox.className = "success-msg";
            messageBox.innerText = "✅ Registration successful!";
            document.getElementById("registerForm").reset();
        } else {
            messageBox.className = "error-msg";
            messageBox.innerText = "❌ " + data.message;
        }
    })
    .catch(error => {
        messageBox.className = "error-msg";
        messageBox.innerText = "Server error!";
    });
});
