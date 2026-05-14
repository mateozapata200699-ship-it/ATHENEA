async function loadHistory() {

    const response =
        await fetch(

            "http://127.0.0.1:8000/history"
        );

    const data =
        await response.json();

    let html = "";

    data.history.forEach(scan => {

        html +=
            "<hr>";

        html +=
            "<p><b>DOMAIN:</b> " +
            scan[0] +
            "</p>";

        html +=
            "<p><b>RISK SCORE:</b> " +
            scan[1] +
            "</p>";

        html +=
            "<p><b>RISK LEVEL:</b> " +
            scan[2] +
            "</p>";

        html +=
            "<p><b>DATE:</b> " +
            scan[3] +
            "</p>";
    });

    document.getElementById(
        "history"
    ).innerHTML = html;
}

loadHistory();
