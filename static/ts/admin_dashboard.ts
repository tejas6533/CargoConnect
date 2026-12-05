
import Chart from "chart.js/auto";

document.addEventListener("DOMContentLoaded", () => {

    console.log("CargoConnect Admin Dashboard loaded!");

    const labelsElement = document.getElementById("chart-labels");
    const dataElement = document.getElementById("chart-data");

    const chartElement = document.getElementById(
        "shipmentChart"
    ) as HTMLCanvasElement | null;

    if (labelsElement && dataElement && chartElement) {

        const labels: string[] = JSON.parse(
            labelsElement.textContent ?? "[]"
        );

        const shipmentData: number[] = JSON.parse(
            dataElement.textContent ?? "[]"
        );

        new Chart(chartElement, {

            type: "bar",

            data: {
                labels: labels,

                datasets: [{
                    label: "Monthly Shipments",
                    data: shipmentData,
                    backgroundColor: "#3b82f6",
                    borderRadius: 7
                }]
            },

            options: {
                responsive: true,
                maintainAspectRatio: true,

                scales: {
                    y: {
                        beginAtZero: true,
                        ticks: {
                            precision: 0
                        }
                    }
                }
            }

        });

    }

});
