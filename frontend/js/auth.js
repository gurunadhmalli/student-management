// // Helper to store JWT token
// function saveToken(token) {
//     localStorage.setItem("token", token);
// }

// function getToken() {
//     return localStorage.getItem("token");
// }

// // Login Form
// const loginForm = document.getElementById("loginForm");
// if (loginForm) {
//     loginForm.addEventListener("submit", async (e) => {
//         e.preventDefault();
//         const username = document.getElementById("username").value;
//         const password = document.getElementById("password").value;

//         try {
//             const res = await fetch("http://localhost:8000/auth/login", {
//                 method: "POST",
//                 headers: { "Content-Type": "application/json" },
//                 body: JSON.stringify({ username, password })
//             });

//             const data = await res.json();
//             if (res.ok) {
//                 saveToken(data.access_token);
//                 window.location.href = "dashboard.html";
//             } else {
//                 document.getElementById("loginError").innerText = data.detail;
//             }
//         } catch (err) {
//             console.error(err);
//         }
//     });
// }

// // Signup Form
// const signupForm = document.getElementById("signupForm");
// if (signupForm) {
//     signupForm.addEventListener("submit", async (e) => {
//         e.preventDefault();
//         const username = document.getElementById("username").value;
//         const password = document.getElementById("password").value;
//         const role = document.getElementById("role").value;

//         try {
//             const res = await fetch("http://localhost:8000/auth/signup", {
//                 method: "POST",
//                 headers: { "Content-Type": "application/json" },
//                 body: JSON.stringify({ username, password, role })
//             });

//             const data = await res.json();
//             if (res.ok) {
//                 alert("Signup successful! Please login.");
//                 window.location.href = "index.html";
//             } else {
//                 document.getElementById("signupError").innerText = data.detail;
//             }
//         } catch (err) {
//             console.error(err);
//         }
//     });
// }
