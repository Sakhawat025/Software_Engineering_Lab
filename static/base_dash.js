// Sidebar collapses
document.querySelectorAll(".g-head").forEach(h => {
    if (h.id === "logoutBtn") {
        h.addEventListener("click", () => document.getElementById("logoutModal").classList.add("show"));
        return;
    }
    h.addEventListener("click", () => {
        const g = h.parentElement, sub = g.querySelector(".sub");
        g.classList.toggle("open");
        if (sub) sub.hidden = !g.classList.contains("open");
    });
});

// Logout actions
document.getElementById("cancelLogout").onclick = () => document.getElementById("logoutModal").classList.remove("show");
document.getElementById("confirmLogout").onclick = () => { alert("Logged out!"); document.getElementById("logoutModal").classList.remove("show"); };

// Avatar preview (for profile photo)
document.getElementById("photoInput").addEventListener("change", (e) => {
    const f = e.target.files[0]; if (!f) return;
    const url = URL.createObjectURL(f);
    document.getElementById("avatar").innerHTML = `<img src="${url}" alt="avatar">`;
});

// Any other common JS code that is needed across multiple pages goes here
