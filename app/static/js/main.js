document.addEventListener('DOMContentLoaded', function ()
    const themeSwitch = document.getElementById('theme-switch');
    const html = document.documentElement;

    const currentTheme = localStorage.getItem('theme') || 'light';
    html.setAttribute('data-bs-theme', currentTheme);
    if (themeSwitch) {
        themeSwitch.checked = currentTheme === 'dark';
    }

    if (themeSwitch) {
        themeSwitch.addEventListener('change', function () {
            if (this.checked) {
                html.setAttribute('data-bs-theme', 'dark');
                localStorage.setItem('theme', 'dark');
            } else {
                html.setAttribute('data-bs-theme', 'light');
                localStorage.setItem('theme', 'light');
            }
        });
    }

    const toastElList = document.querySelectorAll('.toast');
    const toastList = [...toastElList].map(toastEl => new bootstrap.Toast(toastEl, {
        autohide: true,
        delay: 5000
    }));
    toastList.forEach(toast => toast.show());

    const renderCharts = () => {
        const pieChartCanvas = document.getElementById('categoryPieChart');
        if (pieChartCanvas) {
            fetch('/data/category_spending')
                .then(response => response.json())
                .then(data => {
                    new Chart(pieChartCanvas, {
                        type: 'pie',
                        data: {
                            labels: data.labels,
                            datasets: data.datasets
                        },
                        options: {
                            responsive: true,
                            plugins: {
                                legend: {
                                    position: 'top',
                                }
                            }
                        }
                    });
                });
        }

        const barChartCanvas = document.getElementById('monthlyBarChart');
        if (barChartCanvas) {
            fetch('/data/monthly_trends')
                .then(response => response.json())
                .then(data => {
                    new Chart(barChartCanvas, {
                        type: 'bar',
                        data: {
                            labels: data.labels,
                            datasets: data.datasets
                        },
                        options: {
                            responsive: true,
                            scales: {
                                y: {
                                    beginAtZero: true
                                }
                            }
                        }
                    });
                });
        }
    };

    if (window.location.pathname === '/reports') {
        renderCharts();
    }
});
