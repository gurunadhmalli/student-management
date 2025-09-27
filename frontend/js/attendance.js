// const attendanceTableBody = document.querySelector("#attendanceTable tbody");

// async function fetchAttendance() {
//     const token = localStorage.getItem("token");
//     const res = await fetch("http://localhost:8000/attendance/?skip=0&limit=100", {
//         headers: { "Authorization": `Bearer ${token}` }
//     });
//     const attendance = await res.json();

//     attendanceTableBody.innerHTML = "";
//     attendance.forEach(a => {
//         const row = `<tr>
//             <td>${a.id}</td>
//             <td>${a.student_id || ""}</td>
//             <td>${a.subject_id || ""}</td>
//             <td>${a.status || ""}</td>
//             <td>${a.date || ""}</td>
//             <td>${a.teacher_id || ""}</td>
//             <td>--</td>
//         </tr>`;
//         attendanceTableBody.innerHTML += row;
//     });
// }

// if (attendanceTableBody) fetchAttendance();
