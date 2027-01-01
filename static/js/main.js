document.addEventListener('DOMContentLoaded', () => {
    // Auto-dismiss info/success flash alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert-dismissible[data-auto-dismiss="true"]');
    alerts.forEach((alertEl) => {
        window.setTimeout(() => {
            if (window.bootstrap && window.bootstrap.Alert) {
                const instance = window.bootstrap.Alert.getOrCreateInstance(alertEl);
                instance.close();
            } else {
                alertEl.remove();
            }
        }, 5000);
    });
});
