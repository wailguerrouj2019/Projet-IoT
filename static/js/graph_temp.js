async function loadTempChart() {
    const response = await fetch('/api/');
    const data = await response.json();

    const labels = data.map(d => new Date(d.dt).toLocaleTimeString());
    const temps = data.map(d => d.temp);

    const ctx = document.getElementById('tempChart').getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Température (°C)',
                data: temps,
                borderColor: 'rgba(255, 99, 132, 1)',
                backgroundColor: 'rgba(255, 99, 132, 0.2)',
                tension: 0.3,
            }]
        },
        options: {
            responsive: true,
            scales: {
                x: { display: true, title: { display: true, text: 'Heure' } },
                y: { display: true, title: { display: true, text: 'Température (°C)' } }
            }
        }
    });
}

loadTempChart();
