// =========================
// LOAD STATUS
// =========================

async function loadStatus() {

    try {

        const response = await fetch(
            "http://127.0.0.1:8000/status"
        );

        const data = await response.json();

        document.getElementById("status")
            .innerText = data.core.toUpperCase();

    } catch {

        document.getElementById("status")
            .innerText = "OFFLINE";
    }
}

// =========================
// LIVE CLOCK
// =========================

function updateClock() {

    const now = new Date();

    document.getElementById("clock")
        .innerText = now.toLocaleTimeString();
}

// =========================
// LOAD MODULES
// =========================

function loadModules() {

    const modules = [

        "CORE ENGINE",
        "MEMORY ENGINE",
        "PROFILE ENGINE",
        "OSINT ENGINE",
        "ANALYTICS ENGINE",
        "AI ENGINE",
        "FASTAPI ENGINE"
    ];

    const list =
        document.getElementById("modules");

    list.innerHTML = "";

    modules.forEach(module => {

        const item =
            document.createElement("li");

        item.textContent = module;

        list.appendChild(item);
    });
}

// =========================
// THREAT MATRIX
// =========================

function simulateThreats() {

    const threats = [

        "NO THREATS DETECTED",
        "NETWORK STABLE",
        "SYSTEM SECURE",
        "MONITORING ACTIVE"
    ];

    const randomThreat =
        threats[
            Math.floor(
                Math.random() * threats.length
            )
        ];

    document.getElementById("threats")
        .innerText = randomThreat;
}

// =========================
// START SYSTEM
// =========================

loadStatus();

loadModules();

simulateThreats();

setInterval(updateClock, 1000);

setInterval(simulateThreats, 4000);
