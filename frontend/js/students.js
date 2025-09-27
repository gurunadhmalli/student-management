// const studentsTableBody = document.querySelector("#studentsTable tbody");

// async function fetchStudents() {
//     const token = localStorage.getItem("token");
//     const res = await fetch("http://localhost:8000/students/?skip=0&limit=100", {
//         headers: { "Authorization": `Bearer ${token}` }
//     });
//     const students = await res.json();

//     studentsTableBody.innerHTML = "";
//     students.forEach(s => {
//         const row = `<tr>
//             <td>${s.id}</td>
//             <td>${s.username || ""}</td>
//             <td>${s.role || ""}</td>
//             <td>--</td>
//         </tr>`;
//         studentsTableBody.innerHTML += row;
//     });
// }

// if (studentsTableBody) fetchStudents();
