async function loadAdmin() {

    const status =
        await fetch(
            "http://127.0.0.1:8000/status"
        );

    const statusData =
        await status.json();

    document.getElementById(
        "stats"
    ).innerText =

        "Users: " +
        statusData.users;

    const users =
        await fetch(
            "http://127.0.0.1:8000/users"
        );

    const usersData =
        await users.json();

    let html = "";

    usersData.users.forEach(
        user => {

            html +=
                "<p>" +
                user[0] +
                "</p>";
        }
    );

    document.getElementById(
        "users"
    ).innerHTML = html;
}

loadAdmin();
