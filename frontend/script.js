
// Example community reports

const reports = [
    {
        title: "Damaged Road",
        location: "Kathmandu, Bagmati",
        category: "Roads",
        status: "Pending"
    },

    {
        title: "Broken Streetlight",
        location: "Pokhara, Gandaki",
        category: "Streetlights",
        status: "Resolved"
    },

    {
        title: "Garbage Collection Issue",
        location: "Bharatpur, Bagmati",
        category: "Waste Management",
        status: "In Progress"
    }
];


// Select the report container

const reportList =
    document.getElementById("report-list");


// Display each report

reports.forEach(function(report) {

    const card = document.createElement("div");

    card.className = "report-card";

    // Create elements safely

    const title = document.createElement("h3");
    title.textContent = report.title;

    const location = document.createElement("p");
    location.textContent = "📍 " + report.location;

    const category = document.createElement("p");
    category.textContent = "Category: " + report.category;

    const status = document.createElement("span");

    status.className = "status";

    if (report.status === "Resolved") {
        status.classList.add("resolved");
    }

    status.textContent = report.status;

    // Add elements to card

    card.appendChild(title);
    card.appendChild(location);
    card.appendChild(category);
    card.appendChild(status);

    reportList.appendChild(card);

});


// Calculate example statistics

document.getElementById("total-reports").textContent =
    reports.length;

document.getElementById("resolved-reports").textContent =
    reports.filter(function(report) {
        return report.status === "Resolved";
    }).length;
