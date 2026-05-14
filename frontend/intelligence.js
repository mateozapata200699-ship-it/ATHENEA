async function analyze() {

    const domain =
        document.getElementById(
            "domain"
        ).value;

    const response =
        await fetch(

            "http://127.0.0.1:8000/domain",

            {

                method: "POST",

                headers: {

                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify({

                    domain: domain
                })
            }
        );

    const data =
        await response.json();

    let html = "";

    if (data.error) {

        html +=
            "<p>" +
            data.error +
            "</p>";

    } else {

        html +=
            "<p><b>DOMAIN:</b> " +
            data.domain +
            "</p>";

        html +=
            "<p><b>IP:</b> " +
            data.ip +
            "</p>";

        html +=
            "<p><b>STATUS:</b> " +
            data.status_code +
            "</p>";

        html +=
            "<p><b>TIME:</b> " +
            data.response_time +
            "s</p>";

        html +=
            "<p><b>SERVER:</b> " +
            data.server +
            "</p>";

        html +=
            "<p><b>CONTENT:</b> " +
            data.content_type +
            "</p>";

        html +=
            "<hr>";

        html +=
            "<h2>RISK ANALYSIS</h2>";

        html +=
            "<p><b>RISK SCORE:</b> " +
            data.risk_score +
            "</p>";

        html +=
            "<p><b>RISK LEVEL:</b> " +
            data.risk_level +
            "</p>";
    }

    document.getElementById(
        "results"
    ).innerHTML = html;
}
