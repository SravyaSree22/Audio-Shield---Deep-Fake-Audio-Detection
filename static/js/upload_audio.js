// document.addEventListener("DOMContentLoaded", () => {

//     // ==============================
//     // ELEMENT REFERENCES
//     // ==============================
//     const dropZone = document.getElementById("dropZone");
//     const audioInput = document.getElementById("audioInput");
//     const scanBtn = document.getElementById("scanBtn");
//     const laser = document.querySelector(".laser");
//     const audioPreviewSection = document.getElementById("audioPreviewSection");
//     const mainAudio = document.getElementById("mainAudio");
//     const resultCard = document.getElementById("resultCard");
//     const messageBox = document.getElementById("messageBox");

//     const verdictText = document.getElementById("verdictText");
//     const realValue = document.getElementById("realValue");
//     const fakeValue = document.getElementById("fakeValue");
//     const downloadBtn = document.getElementById("downloadPdf");

//     let resultChart = null;

//     // ==============================
//     // CLICK TO OPEN FILE SELECT
//     // ==============================
//     if (dropZone) {
//         dropZone.addEventListener("click", () => audioInput.click());
//     }

//     // ==============================
//     // DRAG & DROP SUPPORT
//     // ==============================
//     if (dropZone) {

//         dropZone.addEventListener("dragover", (e) => {
//             e.preventDefault();
//             dropZone.classList.add("drag-over");
//         });

//         dropZone.addEventListener("dragleave", () => {
//             dropZone.classList.remove("drag-over");
//         });

//         dropZone.addEventListener("drop", (e) => {
//             e.preventDefault();
//             dropZone.classList.remove("drag-over");

//             const file = e.dataTransfer.files[0];
//             if (file) {
//                 audioInput.files = e.dataTransfer.files;
//                 handleFile(file);
//             }
//         });
//     }

//     // ==============================
//     // FILE INPUT CHANGE
//     // ==============================
//     audioInput.addEventListener("change", function () {
//         const file = this.files[0];
//         if (file) handleFile(file);
//     });

//     // ==============================
//     // FILE VALIDATION + PREVIEW
//     // ==============================
//     function handleFile(file) {

//         const allowedTypes = [
//             "audio/wav",
//             "audio/x-wav",
//             "audio/mpeg",
//             "audio/mp3"
//         ];

//         const maxSize = 10 * 1024 * 1024; // 10MB

//         if (!allowedTypes.includes(file.type)) {
//             showMessage("❌ Please upload MP3 or WAV file only", "error");
//             audioInput.value = "";
//             return;
//         }

//         if (file.size > maxSize) {
//             showMessage("❌ File too large (Max 10MB)", "error");
//             audioInput.value = "";
//             return;
//         }

//         // Show preview
//         if (audioPreviewSection) audioPreviewSection.style.display = "block";
//         if (mainAudio) mainAudio.src = URL.createObjectURL(file);

//         const title = document.querySelector(".drop-zone-content h3");
//         const subtitle = document.querySelector(".drop-zone-content p");

//         if (title) title.innerText = "DATA LOADED";
//         if (subtitle) subtitle.innerText = file.name;

//         showMessage("✔ File ready for analysis", "success");
//     }

//     // ==============================
//     // UPDATE DOUGHNUT CHART
//     // ==============================
//     function updateChart(real, fake) {

//         const canvas = document.getElementById("resultChart");
//         if (!canvas) return;

//         const ctx = canvas.getContext("2d");

//         if (resultChart) resultChart.destroy();

//         resultChart = new Chart(ctx, {
//             type: "doughnut",
//             data: {
//                 labels: ["Real", "Fake"],
//                 datasets: [{
//                     data: [real, fake],
//                     backgroundColor: ["#00f2ff", "#ff0055"],
//                     borderWidth: 0
//                 }]
//             },
//             options: {
//                 responsive: true,
//                 cutout: "70%",
//                 plugins: {
//                     legend: { display: false }
//                 }
//             }
//         });
//     }

//     // ==============================
//     // SCAN BUTTON CLICK
//     // ==============================
//     scanBtn.addEventListener("click", async () => {

//         const file = audioInput.files[0];

//         if (!file) {
//             showMessage("⚠ Please upload an audio file first", "error");
//             return;
//         }

//         const formData = new FormData();
//         formData.append("audio_file", file);

//         // UI SCANNING MODE
//         scanBtn.innerText = "SCANNING...";
//         scanBtn.disabled = true;
//         if (laser) laser.style.display = "block";
//         if (resultCard) resultCard.style.display = "none";

//         try {

//             const response = await fetch("/process_audio", {
//                 method: "POST",
//                 body: formData
//             });

//             if (!response.ok) {
//                 throw new Error("Server responded with error");
//             }

//             const data = await response.json();

//             if (data.status !== "success") {
//                 throw new Error(data.message || "Processing failed");
//             }

//             // STOP SCANNING
//             if (laser) laser.style.display = "none";
//             scanBtn.innerText = "ANALYZE AGAIN";
//             scanBtn.disabled = false;

//             // SHOW RESULTS
//             if (resultCard) resultCard.style.display = "block";

//             if (verdictText) {
//                 verdictText.innerText = data.verdict;
//                 verdictText.style.color =
//                     data.verdict === "DEEPFAKE"
//                         ? "#ff0055"
//                         : "#00f2ff";
//             }

//             if (realValue) realValue.innerText = data.real_percent + "%";
//             if (fakeValue) fakeValue.innerText = data.fake_percent + "%";

//             updateChart(data.real_percent, data.fake_percent);
//             // ================================
//             // FORENSIC ANALYSIS (DEEFAKE ONLY)
//             // ================================
//             const forensicSection = document.getElementById("forensicSection");
//             const fakeReasonText = document.getElementById("fakeReasonText");

//             if (data.verdict === "DEEPFAKE") {

//                 if (forensicSection)
//                     { forensicSection.style.display = "block";
//                         forensicSection.style.opacity = "0";
// setTimeout(() => {
//     forensicSection.style.transition = "opacity 0.6s ease";
//     forensicSection.style.opacity = "1";
// }, 50);
//                     }

//                 // Show reason
//                 if (fakeReasonText) {
//                     fakeReasonText.innerText =
//                         "Source Classification: " + data.fake_reason;
//                 }

//                 // Draw radar chart
//                 if (data.forensic_metrics) {
//                     drawRadar(data.forensic_metrics);
//                 }

//             } else {

//                 if (forensicSection)
//                     { forensicSection.style.display = "none";

//                     }

//                 if (fakeReasonText) fakeReasonText.innerText = "";
//             }

//             // DOWNLOAD REPORT
//             if (downloadBtn && data.report_id) {
//                 downloadBtn.onclick = () => {
//                     window.location.href = `/download_report/${data.report_id}`;
//                 };
//             }

//             showMessage("✔ Analysis Completed Successfully", "success");

//         } catch (error) {

//             console.error("Processing Error:", error);

//             if (laser) laser.style.display = "none";
//             scanBtn.innerText = "RETRY SCAN";
//             scanBtn.disabled = false;

//             showMessage("❌ Server error. Please try again.", "error");
//         }
//     });

//     // ==============================
//     // MESSAGE DISPLAY FUNCTION
//     // ==============================
//     function showMessage(text, type) {

//         if (!messageBox) return;

//         messageBox.style.display = "block";
//         messageBox.innerText = text;

//         messageBox.className =
//             type === "success" ? "success-msg" : "error-msg";

//         setTimeout(() => {
//             messageBox.style.display = "none";
//         }, 4000);
//     }

// });
// //radar representataion
// function drawRadar(metrics) {

//     const radarCanvas = document.getElementById("forensicRadar");
//     if (!radarCanvas) return;

//     const ctx = radarCanvas.getContext("2d");

//     // Destroy old chart if exists
//     if (window.forensicRadarChart) {
//         window.forensicRadarChart.destroy();
//     }

//     window.forensicRadarChart = new Chart(ctx, {
//         type: "radar",
//         data: {
//             labels: [
//                 "Pitch Variation",
//                 "Energy Variation",
//                 "Spectral Naturalness"
//             ],
//             datasets: [{
//                 label: "Voice Pattern Signature",
//                 data: [
//                     metrics.pitch_variation,
//                     metrics.energy_variation,
//                     metrics.spectral_flatness
//                 ],
//                 fill: true,
//                 backgroundColor: "rgba(188, 19, 254, 0.3)",
//                 borderColor: "#bc13fe",
//                 pointBackgroundColor: "#ffffff",
//                 pointBorderColor: "#bc13fe",
//                 pointHoverBackgroundColor: "#bc13fe",
//                 borderWidth: 3,
                
//             }]
//         },
//         options: {
//             responsive: true,
//             maintainAspectRatio: false,
//             layout: {
//                 padding: {
//                     top: 20,
//                     bottom: 20,
//                     left: 50,  // Gives room for "Spectral Naturalness"
//                     right: 50  // Gives room for "Energy Variation"
//                 }
//             },
//             scales: {
//                 r: {
//                     suggestedMin: 0,
//                     suggestedMax: 100,
//                     grid: { color: "rgba(255,255,255,0.2)" },
//                     angleLines: { color: "rgba(255,255,255,0.2)" },
//                    pointLabels: {
//                         color: "#00f2ff", // Cyan labels for contrast
//                         font: { size: 14, weight: 'bold',family:'Poppins' }
//                     },
//                     padding: 20,
//                         ticks: {display:false}
//                 }
//             },
//             plugins: {
//                 legend: {
//                     display: false
//                 }
//             },
//             animation: {
//                 duration: 2000,
//                 easing: 'easeOutQuart'
//             }
//         }
//     });
// }

// new
document.addEventListener("DOMContentLoaded", () => {

    // ==============================
    // ELEMENT REFERENCES
    // ==============================
    const dropZone = document.getElementById("dropZone");
    const audioInput = document.getElementById("audioInput");
    const scanBtn = document.getElementById("scanBtn");
    const laser = document.querySelector(".laser");
    const audioPreviewSection = document.getElementById("audioPreviewSection");
    const mainAudio = document.getElementById("mainAudio");
    const resultCard = document.getElementById("resultCard");
    const messageBox = document.getElementById("messageBox");

    const verdictText = document.getElementById("verdictText");
    const realValue = document.getElementById("realValue");
    const fakeValue = document.getElementById("fakeValue");
    const downloadBtn = document.getElementById("downloadPdf");

    const comparisonCard = document.getElementById("comparisonCard");

    let resultChart = null;

    // ==============================
    // CLICK TO OPEN FILE SELECT
    // ==============================
    dropZone.addEventListener("click", () => audioInput.click());

    // ==============================
    // DRAG & DROP SUPPORT
    // ==============================
    dropZone.addEventListener("dragover", (e) => {
        e.preventDefault();
        dropZone.classList.add("drag-over");
    });

    dropZone.addEventListener("dragleave", () => {
        dropZone.classList.remove("drag-over");
    });

    dropZone.addEventListener("drop", (e) => {
        e.preventDefault();
        dropZone.classList.remove("drag-over");

        const file = e.dataTransfer.files[0];
        if (file) {
            audioInput.files = e.dataTransfer.files;
            handleFile(file);
        }
    });

    // ==============================
    // FILE INPUT CHANGE
    // ==============================
    audioInput.addEventListener("change", function () {
        const file = this.files[0];
        if (file) handleFile(file);
    });

    // ==============================
    // FILE VALIDATION + PREVIEW
    // ==============================
    function handleFile(file) {

        const allowedTypes = [
            "audio/wav",
            "audio/x-wav",
            "audio/mpeg",
            "audio/mp3"
        ];

        const maxSize = 10 * 1024 * 1024; // 10MB

        if (!allowedTypes.includes(file.type)) {
            showMessage("❌ Please upload MP3 or WAV file only", "error");
            audioInput.value = "";
            return;
        }

        if (file.size > maxSize) {
            showMessage("❌ File too large (Max 10MB)", "error");
            audioInput.value = "";
            return;
        }

        // Show preview
        audioPreviewSection.style.display = "block";
        mainAudio.src = URL.createObjectURL(file);

        const title = document.querySelector(".drop-zone-content h3");
        const subtitle = document.querySelector(".drop-zone-content p");

        title.innerText = "DATA LOADED";
        subtitle.innerText = file.name;

        showMessage("✔ File ready for analysis", "success");
    }

    // ==============================
    // UPDATE DOUGHNUT CHART
    // ==============================
    function updateChart(real, fake) {

        const canvas = document.getElementById("resultChart");
        const ctx = canvas.getContext("2d");

        if (resultChart) resultChart.destroy();

        resultChart = new Chart(ctx, {
            type: "doughnut",
            data: {
                labels: ["Real", "Fake"],
                datasets: [{
                    data: [real, fake],
                    backgroundColor: ["#00f2ff", "#ff0055"],
                    borderWidth: 0
                }]
            },
            options: {
                responsive: true,
                cutout: "70%",
                plugins: {
                    legend: { display: false }
                }
            }
        });
    }

    // ==============================
    // SCAN BUTTON CLICK
    // ==============================
    scanBtn.addEventListener("click", async () => {

        const file = audioInput.files[0];

        if (!file) {
            showMessage("⚠ Please upload an audio file first", "error");
            return;
        }

        const formData = new FormData();
        formData.append("audio_file", file);

        // 🔵 Enable SCANNING MODE
        scanBtn.innerText = "SCANNING...";
        scanBtn.disabled = true;
        laser.style.display = "block";
        resultCard.style.display = "none";
        comparisonCard.style.display = "none";

        try {

            const response = await fetch("/process_audio", {
                method: "POST",
                body: formData
            });

            if (!response.ok) {
                throw new Error("Server responded with error");
            }

            const data = await response.json();

            if (data.status !== "success") {
                throw new Error(data.message || "Processing failed");
            }

            // Disable scanning
            laser.style.display = "none";
            scanBtn.innerText = "ANALYZE AGAIN";
            scanBtn.disabled = false;

            // SHOW RESULTS
            resultCard.style.display = "block";

            verdictText.innerText = data.verdict;
            verdictText.style.color =
                data.verdict === "DEEPFAKE" ? "#ff0055" : "#00f2ff";

            realValue.innerText = data.real_percent + "%";
            fakeValue.innerText = data.fake_percent + "%";

            updateChart(data.real_percent, data.fake_percent);

            // ================================
            // FORENSIC ANALYSIS (ONLY IF FAKE)
            // ================================
            const forensicSection = document.getElementById("forensicSection");
            const fakeReasonText = document.getElementById("fakeReasonText");

            if (data.verdict === "DEEPFAKE") {

                forensicSection.style.display = "block";
                forensicSection.style.opacity = "0";

                setTimeout(() => {
                    forensicSection.style.transition = "opacity 0.6s ease";
                    forensicSection.style.opacity = "1";
                }, 50);

                // Show reason
                fakeReasonText.innerText =
                    "Source Classification: " + data.fake_reason;

                // Draw radar chart
                if (data.forensic_metrics) {
                    drawRadar(data.forensic_metrics);
                }

                // SHOW COMPARISON SECTION
                comparisonCard.style.display = "block";
                comparisonCard.style.opacity = "0";

                setTimeout(() => {
                    comparisonCard.style.transition = "opacity 0.6s ease";
                    comparisonCard.style.opacity = "1";
                }, 100);

            } else {
                forensicSection.style.display = "none";
                fakeReasonText.innerText = "";
                comparisonCard.style.display = "none";
            }

            // DOWNLOAD REPORT HANDLER
            if (downloadBtn && data.report_id) {
                downloadBtn.onclick = () => {
                    window.location.href = `/download_report/${data.report_id}`;
                };
            }

            showMessage("✔ Analysis Completed Successfully", "success");

        } catch (error) {

            console.error("Processing Error:", error);

            laser.style.display = "none";
            scanBtn.innerText = "RETRY SCAN";
            scanBtn.disabled = false;

            showMessage("❌ Server error. Please try again.", "error");
        }
    });

    // ==============================
    // MESSAGE DISPLAY FUNCTION
    // ==============================
    function showMessage(text, type) {

        messageBox.style.display = "block";
        messageBox.innerText = text;

        messageBox.className =
            type === "success" ? "success-msg" : "error-msg";

        setTimeout(() => {
            messageBox.style.display = "none";
        }, 4000);
    }

});

// ==============================
// RADAR CHART FUNCTION
// ==============================
function drawRadar(metrics) {

    const radarCanvas = document.getElementById("forensicRadar");
    const ctx = radarCanvas.getContext("2d");

    if (window.forensicRadarChart) {
        window.forensicRadarChart.destroy();
    }

    window.forensicRadarChart = new Chart(ctx, {
        type: "radar",
        data: {
            labels: [
                "Pitch Variation",
                "Energy Variation",
                "Spectral Naturalness"
            ],
            datasets: [{
                label: "Voice Pattern Signature",
                data: [
                    metrics.pitch_variation,
                    metrics.energy_variation,
                    metrics.spectral_flatness
                ],
                fill: true,
                backgroundColor: "rgba(188, 19, 254, 0.3)",
                borderColor: "#bc13fe",
                pointBackgroundColor: "#ffffff",
                borderWidth: 3,
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            scales: {
                r: {
                    suggestedMin: 0,
                    suggestedMax: 100,
                    grid: { color: "rgba(255,255,255,0.2)" },
                    angleLines: { color: "rgba(255,255,255,0.2)" },
                    pointLabels: {
                        color: "#00f2ff",
                        font: { size: 14, weight: 'bold', family: 'Poppins' }
                    },
                    ticks: { display: false }
                }
            },
            plugins: { legend: { display: false } },
            animation: {
                duration: 1800,
                easing: "easeOutQuart"
            }
        }
    });
}
document.getElementById('scanBtn').addEventListener('click', function() {
    // 1. Show your scanning animation (if you have one)
    
    // 2. Simulate analysis completion (Replace with your actual Fetch/API call)
    setTimeout(() => {
        const layout = document.getElementById('mainLayout');
        const results = document.querySelectorAll('.result-hidden');
        
        // Change grid to 4 columns
        layout.classList.add('active-results');
        
        // Show the other 3 cards
        results.forEach(card => {
            card.classList.remove('result-hidden');
            card.classList.add('result-show');
        });

        // Update Button Text
        this.innerText = "ANALYZE AGAIN";
    }, 1500); // 1.5 second delay to simulate AI processing
});



document.getElementById('scanBtn').addEventListener('click', function() {
    // 1. You would normally get this result from your backend API
    const isFake = false; // Change to true to test the 4-card layout
    
    const layout = document.getElementById('mainLayout');
    const resultCard = document.getElementById('resultCard');
    const forensicCard = document.getElementById('forensicSection');
    const comparisonCard = document.getElementById('comparisonCard');
    const verdictText = document.getElementById('verdictText');

    // Clean up previous state
    layout.classList.remove('layout-real', 'layout-fake');
    [resultCard, forensicCard, comparisonCard].forEach(c => c.classList.add('result-hidden'));

    if (isFake) {
        // --- CASE: FAKE ---
        layout.classList.add('layout-fake');
        resultCard.classList.replace('result-hidden', 'result-show');
        forensicCard.classList.replace('result-hidden', 'result-show');
        comparisonCard.classList.replace('result-hidden', 'result-show');
        
        verdictText.innerText = "DEEPFAKE";
        verdictText.style.color = "#ff0055"; // Pink glow for fake
    } else {
        // --- CASE: REAL ---
        layout.classList.add('layout-real');
        resultCard.classList.replace('result-hidden', 'result-show');
        // Forensic and Comparison remain hidden
        
        verdictText.innerText = "REAL VOICE";
        verdictText.style.color = "#00f2ff"; // Cyan glow for real
    }
    
    this.innerText = "ANALYZE AGAIN";
});



//10-03-26 feature
let forensicMap; 

function initTraceMap(prediction) {
    // Destroy previous map instance if it exists (prevents errors)
    if (forensicMap) { forensicMap.remove(); }

    const suspiciousNodes = [
        { city: "Proxy Node: Moscow, RU", lat: 55.75, lng: 37.61 },
        { city: "Encrypted Tunnel: Lagos, NG", lat: 6.52, lng: 3.37 },
        { city: "IP Mask: Shenzhen, CN", lat: 22.54, lng: 114.05 },
        { city: "Relay Node: Kyiv, UA", lat: 50.45, lng: 30.52 }
    ];

    const target = prediction === 'DEEPFAKE' 
        ? suspiciousNodes[Math.floor(Math.random() * suspiciousNodes.length)]
        : { city: "Authorized Source: India Gateway", lat: 20.59, lng: 78.96 };

    // Initialize Map - using a dark-mode theme
    forensicMap = L.map('map', { zoomControl: false }).setView([20, 0], 1);

    L.tileLayer('https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png', {
        attribution: '&copy; CartoDB'
    }).addTo(forensicMap);

    const markerColor = prediction === 'DEEPFAKE' ? '#ff0055' : '#00f2ff';
    
    L.circleMarker([target.lat, target.lng], {
        color: markerColor,
        fillColor: markerColor,
        fillOpacity: 0.6,
        radius: 8,
        weight: 2
    }).addTo(forensicMap);

    // This "FlyTo" creates the high-tech zoom effect
    setTimeout(() => {
        forensicMap.flyTo([target.lat, target.lng], 4, {
            animate: true,
            duration: 3 
        });
        document.getElementById('locationText').innerText = target.city;
    }, 800);
}