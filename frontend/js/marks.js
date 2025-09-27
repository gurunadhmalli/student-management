// const marksTableBody = document.querySelector("#marksTable tbody");

// async function fetchMarks() {
//     const token = localStorage.getItem("token");
//     const res = await fetch("http://localhost:8000/marks_assignments/marks?skip=0&limit=100", {
//         headers: { "Authorization": `Bearer ${token}` }
//     });
//     const marks = await res.json();

//     marksTableBody.innerHTML = "";
//     marks.forEach(m => {
//         const row = `<tr>
//             <td>${m.id}</td>
//             <td>${m.student_id || ""}</td>
//             <td>${m.subject_id || ""}</td>
//             <td>${m.marks_obtained || ""}</td>
//             <td>${m.teacher_id || ""}</td>
//             <td>--</td>
//         </tr>`;
//         marksTableBody.innerHTML += row;
//     });
// }

if (marksTableBody) fetchMarks();
