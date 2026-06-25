const fallbackEquipment = [
    {
        equipment_id: "P-100",
        name: "Pump A",
        location: "Boiler Room",
        status: "Healthy",
        action: "Maintenance"
    },
    {
        equipment_id: "V-200",
        name: "Valve B",
        location: "Processing Line 2",
        status: "Fault",
        action: "Repair"
    },
    {
        equipment_id: "S-300",
        name: "Sensor C",
        location: "Cooling Tower",
        status: "Warning",
        action: "Inspect"
    }
];

async function loadEquipmentData() {
    try {
        const response = await fetch("../dashboard_data.json");
        if (!response.ok) {
            throw new Error("Dashboard JSON unavailable.");
        }
        return await response.json();
    } catch (error) {
        return fallbackEquipment;
    }
}

function getStatusClass(status) {
    return `status-${status.toLowerCase()}`;
}

function renderSummary(equipment) {
    const healthyCount = equipment.filter((item) => item.status === "Healthy").length;
    const attentionCount = equipment.length - healthyCount;

    document.querySelector("#total-count").textContent = equipment.length;
    document.querySelector("#healthy-count").textContent = healthyCount;
    document.querySelector("#attention-count").textContent = attentionCount;
}

function renderEquipmentCards(equipment) {
    const grid = document.querySelector("#equipment-grid");
    grid.innerHTML = "";

    equipment.forEach((item) => {
        const card = document.createElement("article");
        card.className = "equipment-card";
        card.innerHTML = `
            <div>
                <div class="equipment-top">
                    <div>
                        <h3 class="equipment-name">${item.name}</h3>
                        <p class="equipment-location">${item.location}</p>
                    </div>
                    <span class="status-badge ${getStatusClass(item.status)}">${item.status}</span>
                </div>
                <div class="equipment-meta">
                    Equipment ID: <strong>${item.equipment_id}</strong>
                </div>
            </div>
            <button class="equipment-action" type="button">${item.action}</button>
        `;

        const button = card.querySelector("button");
        button.addEventListener("click", () => {
            button.textContent = "Action Logged";
            button.disabled = true;
        });

        grid.appendChild(card);
    });
}

async function initializeDashboard() {
    const equipment = await loadEquipmentData();
    renderSummary(equipment);
    renderEquipmentCards(equipment);
}

initializeDashboard();
