
// LocalFix API address
const API_URL = "http://127.0.0.1:5000/api/reports";

// Select HTML elements
const reportList = document.getElementById("report-list");
const totalReports = document.getElementById("total-reports");
const resolvedReports = document.getElementById("resolved-reports");

const problemForm = document.getElementById("problem-form");
const formMessage = document.getElementById("form-message");
const submitButton = document.getElementById("submit-btn");


// Display reports received from the database
function displayReports(reports) {

    reportList.innerHTML = "";

    reports.forEach(function(report) {

        const card = document.createElement("div");
        card.className = "report-card";

        const title = document.createElement("h3");
        title.textContent = report.title;

        const location = document.createElement("p");
        location.textContent =
            `📍 ${report.municipality}, ${report.district}, ${report.province}`;

        const category = document.createElement("p");
        category.textContent = "Category: " + report.category;

        const ward = document.createElement("p");
        ward.textContent = "Ward: " + report.ward;

        const status = document.createElement("span");
        status.className = "status";

        if (report.status === "Resolved") {
            status.classList.add("resolved");
        } else if (report.status === "In Progress") {
            status.classList.add("in-progress");
        }

        status.textContent = report.status;

        card.appendChild(title);
        card.appendChild(location);
        card.appendChild(category);
        card.appendChild(ward);
        card.appendChild(status);

        reportList.appendChild(card);
    });

    // Update statistics using real database reports
    totalReports.textContent = reports.length;

    resolvedReports.textContent = reports.filter(function(report) {
        return report.status === "Resolved";
    }).length;
}


// Get reports from Flask
async function loadReports() {

    try {

        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("Could not load reports.");
        }

        const reports = await response.json();

        displayReports(reports);

    } catch (error) {

        console.error("Error loading reports:", error);

        reportList.textContent =
            "Unable to load reports. Please check that the backend is running.";
    }
}


// Submit a new report to Flask
problemForm.addEventListener("submit", async function(event) {

    event.preventDefault();

    // Collect form values
    const report = {
        title: document.getElementById("title").value.trim(),
        description: document.getElementById("description").value.trim(),
        category: document.getElementById("category").value,
        province: document.getElementById("province").value.trim(),
        district: document.getElementById("district").value.trim(),
        municipality: document.getElementById("municipality").value.trim(),
        ward: document.getElementById("ward").value.trim()
    };

    formMessage.textContent = "Submitting your report...";
    submitButton.disabled = true;

    try {

        const response = await fetch(API_URL, {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(report)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.message || "Report submission failed.");
        }

        formMessage.textContent =
            "Success! Your report has been submitted.";

        formMessage.style.color = "green";

        // Clear the form
        problemForm.reset();

        // Reload reports from the database
        await loadReports();

    } catch (error) {

        console.error("Submission error:", error);

        formMessage.textContent = error.message ||
            "Something went wrong. Please try again.";

        formMessage.style.color = "red";

    } finally {

        submitButton.disabled = false;
    }
});


// Load saved reports when the website opens
loadReports();
