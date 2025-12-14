async function fetchLatest() {
    try {
        const response = await fetch('/api/');
        const data = await response.json();

        if (data.length > 0) {
            const last = data[data.length - 1];
            const dt = new Date(last.dt);
            const now = new Date();
            const diffSeconds = Math.floor((now - dt) / 1000);
            const timeText = diffSeconds < 60 ? `il y a ${diffSeconds} sec` : `il y a ${Math.floor(diffSeconds/60)} min`;

            document.getElementById('temp-value').textContent = last.temp + ' °C';
            document.getElementById('hum-value').textContent = last.hum + ' %';
            document.getElementById('temp-time').textContent = timeText;
            document.getElementById('hum-time').textContent = timeText;
        }
    } catch (error) {
        console.error('Erreur fetch:', error);
    }
}

// Rafraîchir toutes les 5 secondes
fetchLatest();
setInterval(fetchLatest, 5000);
