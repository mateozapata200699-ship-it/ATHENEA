async function login() {

    const username =
        document.getElementById("username").value;

    const password =
        document.getElementById("password").value;

    const message =
        document.getElementById("message");

    try {

        const response =
            await fetch(
                "http://127.0.0.1:8000/login",
                {

                    method: "POST",

                    headers: {

                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({

                        username: username,
                        password: password
                    })
                }
            );

        const data =
            await response.json();

        if (data.access) {

            localStorage.setItem(

                "athenea_token",

                data.token
            );

            message.innerText =
                data.message;

            message.style.color =
                "#00ff88";

            setTimeout(() => {

                window.location.href =
                    "index.html";

            }, 1000);

        } else {

            message.innerText =
                data.message;

            message.style.color =
                "red";
        }

    } catch {

        message.innerText =
            "SERVER OFFLINE";

        message.style.color =
            "orange";
    }
}
