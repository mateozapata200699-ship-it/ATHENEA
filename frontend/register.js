async function register() {

    const username =
        document.getElementById("username").value;

    const password =
        document.getElementById("password").value;

    const message =
        document.getElementById("message");

    try {

        const response =
            await fetch(
                "http://127.0.0.1:8000/register",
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

        message.innerText =
            data.message;

        if (data.success) {

            message.style.color =
                "#00ff88";

        } else {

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
