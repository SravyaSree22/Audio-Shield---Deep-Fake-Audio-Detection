// ================================
// DASHBOARD.JS – AudioShield
// ================================

// Run after page loads
document.addEventListener("DOMContentLoaded", () => {

    // ---------------------------
    // REAL vs FAKE CHART
    // ---------------------------
    const chartCanvas = document.getElementById("summaryChart");

    if (chartCanvas) {
        const realCount = Number(chartCanvas.getAttribute("data-real") || 0);
        const fakeCount = Number(chartCanvas.getAttribute("data-fake") || 0);

        new Chart(chartCanvas, {
            type: "bar",
            data: {
                labels: ["Real Audio", "Deepfake Audio"],
                datasets: [
                    {
                        label: "Count",
                        data: [realCount, fakeCount],
                        backgroundColor: ["#4ade80", "#f87171"],
                        borderRadius: 10
                    }
                ]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { display: false }
                },
                scales: {
                    y: {
                        grid:{color: "rgba(255,255,255,0.1)"},
                        ticks: {
                            color: "#38bdf8",font:{weight:'bold',family:'Poppins'}
                        }
                    },
                    x: {
                        ticks: {
                            color: "#ffffff"
                        }
                    }
                
                }
            }
        });
    }

});
