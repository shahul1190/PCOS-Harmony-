document.addEventListener("DOMContentLoaded", () => {
  // Dark mode toggle button
  const toggleBtn = document.createElement("button");
  toggleBtn.className = "btn btn-sm btn-outline-light ms-2";
  toggleBtn.innerHTML = "<i class='fa fa-moon'></i>";
  document.querySelector(".navbar .container").appendChild(toggleBtn);

  // Load saved preference
  if (localStorage.getItem("theme") === "dark") {
    document.body.classList.add("dark-mode");
    toggleBtn.innerHTML = "<i class='fa fa-sun'></i>";
  }

  toggleBtn.addEventListener("click", () => {
    document.body.classList.toggle("dark-mode");

    if (document.body.classList.contains("dark-mode")) {
      toggleBtn.innerHTML = "<i class='fa fa-sun'></i>";
      localStorage.setItem("theme", "dark");
    } else {
      toggleBtn.innerHTML = "<i class='fa fa-moon'></i>";
      localStorage.setItem("theme", "light");
    }
  });

  // Example: Fetch API data and log to console
  async function fetchDailyLogs() {
    try {
      const response = await fetch("/api/dailylogs/");
      if (!response.ok)
