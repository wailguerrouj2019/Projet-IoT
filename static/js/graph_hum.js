async function loadHumChart() {
    const response = await fetch('/api/');
    const data = await response.json();

    const labels = data.map(d => new Date(d.dt).toLocaleTimeString());
    const hums = data.map(d => d.hum);

    const ctx = document.getElementById('humChart').getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Humidité (%)',
                data: hums,
                borderColor: 'rgba(54, 162, 235, 1)',
                backgroundColor: 'rgba(54, 162, 235, 0.2)',
                tension: 0.3,
            }]
        },
        options: {
            responsive: true,
            scales: {
                x: { display: true, title: { display: true, text: 'Heure' } },
                y: { display: true, title: { display: true, text: 'Humidité (%)' } }
            }
        }
    });
}

loadHumChart();
