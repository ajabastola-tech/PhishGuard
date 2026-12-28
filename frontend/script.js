
async function scanWebsite() {
    const url = document.getElementById("urlInput").value.trim();
    const status = document.getElementById("status");
    const results = document.getElementById("results");
    const button = document.getElementById("scanButton");

    if (!url) {
        status.textContent = "Please enter a website URL.";
        return;
    }

    button.disabled = true;
    status.textContent = "Analyzing website...";
    results.classList.add("hidden");

    try {
        const response = await fetch(
            "https://phishguard-yas2.onrender.com/api/scan",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ url: url })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Scan failed.");
        }

        document.getElementById("score").textContent =
            data.risk_score + "/100";

        document.getElementById("riskLevel").textContent =
            data.risk_level + " Risk";

        document.getElementById("domain").textContent =
            data.domain;

        document.getElementById("https").textContent =
            data.https ? "Available" : "Not available";

        const findings = document.getElementById("findings");
        findings.innerHTML = "";

        if (data.findings.length === 0) {
            const item = document.createElement("li");
            item.textContent = "No suspicious indicators detected.";
            findings.appendChild(item);
        } else {
            data.findings.forEach(finding => {
                const item = document.createElement("li");
                item.textContent = finding;
                findings.appendChild(item);
            });
        }

        document.getElementById("disclaimer").textContent =
            data.message;

        results.classList.remove("hidden");
        status.textContent = "Scan completed successfully.";

    } catch (error) {
        status.textContent =
            "Error: " + error.message +
            " Make sure the Python server is running.";
    } finally {
        button.disabled = false;
    }
}
