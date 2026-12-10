document.addEventListener("DOMContentLoaded", () => {
    const currentPath = window.location.pathname.replace(/\/$/, "") || "/";
    document.querySelectorAll(".menu-item").forEach((item) => {
        const itemPath = new URL(item.href).pathname.replace(/\/$/, "") || "/";
        if (itemPath === currentPath) item.classList.add("active");
    });
});
