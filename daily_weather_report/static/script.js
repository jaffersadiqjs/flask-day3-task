document.addEventListener("DOMContentLoaded", function() {
    let ctx = document.getElementById('tempChart').getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: ['6 AM', '9 AM', '12 PM', '3 PM', '6 PM'],
            datasets: [{
                label: 'Temperature (°C)',
                data: [24, 28, 34, 33, 29],
                borderColor: 'blue',
                fill: false
            }]
        }
    });
});
