// Fetch data from API and render Chart
document.addEventListener('DOMContentLoaded', function() {
    const ctx = document.getElementById('balanceChart');
    if (ctx) {
        fetch('/banking/api/balance')
            .then(response => response.json())
            .then(data => {
                new Chart(ctx, {
                    type: 'line',
                    data: {
                        labels: data.chart_data.labels,
                        datasets: [{
                            label: 'Balance Trend',
                            data: data.chart_data.data,
                            borderColor: 'rgba(37, 99, 235, 1)',
                            backgroundColor: 'rgba(37, 99, 235, 0.1)',
                            fill: true
                        }]
                    },
                    options: {
                        responsive: true,
                        scales: {
                            y: { beginAtZero: true }
                        }
                    }
                });
            });
    }
});