const token = localStorage.getItem(
    "athenea_token"
);

if (!token) {

    window.location.href =
        "login.html";
}

function logout() {

    localStorage.removeItem(
        "athenea_token"
    );

    window.location.href =
        "login.html";
}
