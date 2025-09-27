// const teachersTableBody = document.querySelector("#teachersTable tbody");

// async function fetchTeachers() {
//     const token = localStorage.getItem("token");
//     const res = await fetch("http://localhost:8000/teachers/?skip=0&limit=100", {
//         headers: { "Authorization": `Bearer ${token}` }
//     });
//     const teachers = await res.json();

//     teachersTableBody.innerHTML = "";
//     teachers.forEach(t => {
//         const row = `<tr>
//             <td>${t.id}</td>
//             <td>${t.name || ""}</td>
//             <td>${t.subject_id || ""}</td>
//             <td>${t.class_id || ""}</td>
//             <td>--</td>
//         </tr>`;
//         teachersTableBody.innerHTML += row;
//     });
// }

// if (teachersTableBody) fetchTeachers();
